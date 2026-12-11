import numpy as np

# Raise both arms before detecting the handles.
p0, q0 = get_arm0_gripper_pose()
p1, q1 = get_arm1_gripper_pose()
goto_pose_both(
    np.asarray(p0) + np.array([0.0, 0.0, 0.10]), q0,
    np.asarray(p1) + np.array([0.0, 0.0, 0.10]), q1,
)

h0 = np.asarray(get_handle0_pos(), dtype=float).copy()
h1 = np.asarray(get_handle1_pos(), dtype=float).copy()
if h0.shape != (3,) or h1.shape != (3,):
    raise ValueError("Handle positions must be three-dimensional.")
if not (np.all(np.isfinite(h0)) and np.all(np.isfinite(h1))):
    raise ValueError("Invalid handle positions.")

direction = h1 - h0
direction[2] = 0.0
separation = np.linalg.norm(direction)
if separation < 0.05:
    raise ValueError("Detected handles are too close to determine opposing approaches.")
direction /= separation


def sideways_quaternion(inward):
    # Local gripper y points upward; local gripper z points toward the pot.
    yaw = np.arctan2(inward[1], inward[0])
    c = np.cos(yaw / 2.0)
    s = np.sin(yaw / 2.0)
    quaternion = 0.5 * np.array([c - s, c - s, c + s, c + s])
    return quaternion / np.linalg.norm(quaternion)


q0 = sideways_quaternion(direction)
q1 = sideways_quaternion(-direction)

# Use one grasp height so the pot remains level during the lift.
grasp_height = float((h0[2] + h1[2]) / 2.0)
h0[2] = grasp_height
h1[2] = grasp_height

pre0 = h0 - 0.12 * direction
pre1 = h1 + 0.12 * direction
clearance = np.array([0.0, 0.0, 0.08])

open_gripper_arm0()
open_gripper_arm1()

goto_pose_both(pre0 + clearance, q0, pre1 + clearance, q1)
goto_pose_both(pre0, q0, pre1, q1)

# Approach both handles horizontally from opposite sides.
for fraction in np.linspace(0.0, 1.0, 7)[1:]:
    target0 = pre0 + fraction * (h0 - pre0)
    target1 = pre1 + fraction * (h1 - pre1)
    goto_pose_both(target0, q0, target1, q1)

close_gripper_arm0()
close_gripper_arm1()

# Lift both handles together by 15 cm at equal heights.
for lift in np.linspace(0.01, 0.15, 15):
    offset = np.array([0.0, 0.0, lift])
    goto_pose_both(h0 + offset, q0, h1 + offset, q1)
