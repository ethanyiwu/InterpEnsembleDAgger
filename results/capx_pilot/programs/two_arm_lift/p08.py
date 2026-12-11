import numpy as np

# Raise both arms before detecting the handles.
p0, q0 = get_arm0_gripper_pose()
p1, q1 = get_arm1_gripper_pose()
up = np.array([0.0, 0.0, 0.08])
goto_pose_both(np.asarray(p0) + up, q0, np.asarray(p1) + up, q1)

h0 = np.asarray(get_handle0_pos(), dtype=float).reshape(3)
h1 = np.asarray(get_handle1_pos(), dtype=float).reshape(3)
if not (np.all(np.isfinite(h0)) and np.all(np.isfinite(h1))):
    raise ValueError("Handle detection returned invalid coordinates.")

outward0 = h0 - h1
outward0[2] = 0.0
separation = np.linalg.norm(outward0)
if separation < 0.05:
    raise ValueError("Detected handles are too close to determine side approaches.")
outward0 /= separation
outward1 = -outward0


def sideways_quaternion(inward):
    # Local z points toward the pot; local y points along world +z.
    yaw = np.arctan2(inward[1], inward[0])
    c, s = np.cos(yaw / 2.0), np.sin(yaw / 2.0)
    return 0.5 * np.array([c - s, c - s, c + s, c + s])


q0 = sideways_quaternion(-outward0)
q1 = sideways_quaternion(-outward1)

# Opposite handles share a common grasp height.
grasp_height = float((h0[2] + h1[2]) / 2.0)
g0, g1 = h0.copy(), h1.copy()
g0[2] = g1[2] = grasp_height

pre0 = g0 + 0.10 * outward0
pre1 = g1 + 0.10 * outward1

open_gripper_arm0()
open_gripper_arm1()

p0, _ = get_arm0_gripper_pose()
p1, _ = get_arm1_gripper_pose()
clearance_height = max(float(p0[2]), float(p1[2]), grasp_height + 0.12)
high0, high1 = pre0.copy(), pre1.copy()
high0[2] = high1[2] = clearance_height

goto_pose_both(high0, q0, high1, q1)
goto_pose_both(pre0, q0, pre1, q1)

# Insert horizontally into both handles.
for fraction in np.linspace(0.2, 1.0, 5):
    target0 = pre0 + fraction * (g0 - pre0)
    target1 = pre1 + fraction * (g1 - pre1)
    goto_pose_both(target0, q0, target1, q1)

close_gripper_arm0()
close_gripper_arm1()

# Lift together while keeping both grippers at the same height.
for dz in np.linspace(0.01, 0.15, 15):
    offset = np.array([0.0, 0.0, dz])
    goto_pose_both(g0 + offset, q0, g1 + offset, q1)
