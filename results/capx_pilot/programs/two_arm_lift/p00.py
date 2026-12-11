import numpy as np


def sideways_quaternion(inward):
    # Local y points upward; local z points horizontally toward the pot.
    yaw = np.arctan2(inward[0], -inward[1])
    c = np.cos(yaw / 2.0)
    s = np.sin(yaw / 2.0)
    return np.array([c, c, s, s]) / np.sqrt(2.0)


p0, q0 = get_arm0_gripper_pose()
p1, q1 = get_arm1_gripper_pose()
p0 = np.asarray(p0, dtype=float).copy()
p1 = np.asarray(p1, dtype=float).copy()

# Clear the camera view before locating the handles.
p0[2] += 0.10
p1[2] += 0.10
goto_pose_both(p0, q0, p1, q1)

open_gripper_arm0()
open_gripper_arm1()

h0 = np.asarray(get_handle0_pos(), dtype=float).copy()
h1 = np.asarray(get_handle1_pos(), dtype=float).copy()
if h0.shape != (3,) or h1.shape != (3,):
    raise RuntimeError("Handle detections must each contain three coordinates.")
if not np.all(np.isfinite(np.concatenate((h0, h1)))):
    raise RuntimeError("Handle detections contain invalid coordinates.")

inward0 = h1 - h0
inward0[2] = 0.0
separation = np.linalg.norm(inward0)
if separation < 0.05:
    raise RuntimeError("The detected handles are too close to distinguish.")
inward0 /= separation
inward1 = -inward0

q0 = sideways_quaternion(inward0)
q1 = sideways_quaternion(inward1)

# Use a shared grasp height to keep the pot level.
grasp_height = float((h0[2] + h1[2]) / 2.0)
h0[2] = grasp_height
h1[2] = grasp_height

pre0 = h0 - 0.10 * inward0
pre1 = h1 - 0.10 * inward1
above0 = pre0.copy()
above1 = pre1.copy()
clearance_height = max(p0[2], p1[2], grasp_height + 0.15)
above0[2] = clearance_height
above1[2] = clearance_height

goto_pose_both(above0, q0, above1, q1)
goto_pose_both(pre0, q0, pre1, q1)

# Approach both handles horizontally from opposite sides.
for fraction in np.linspace(0.2, 1.0, 5):
    target0 = pre0 + fraction * (h0 - pre0)
    target1 = pre1 + fraction * (h1 - pre1)
    goto_pose_both(target0, q0, target1, q1)

close_gripper_arm0()
close_gripper_arm1()

# Lift together with equal vertical displacement and fixed orientations.
for lift in np.linspace(0.01, 0.15, 15):
    offset = np.array([0.0, 0.0, lift])
    goto_pose_both(h0 + offset, q0, h1 + offset, q1)
