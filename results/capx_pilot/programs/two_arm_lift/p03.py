import numpy as np

# Raise both grippers before locating the handles.
p0, q0 = get_arm0_gripper_pose()
p1, q1 = get_arm1_gripper_pose()
clearance = np.array([0.0, 0.0, 0.08])
goto_pose_both(np.asarray(p0) + clearance, q0,
               np.asarray(p1) + clearance, q1)

h0 = np.array(get_handle0_pos(), dtype=float, copy=True)
h1 = np.array(get_handle1_pos(), dtype=float, copy=True)

if h0.shape != (3,) or h1.shape != (3,):
    raise ValueError("Handle positions must be three-dimensional.")
if not (np.all(np.isfinite(h0)) and np.all(np.isfinite(h1))):
    raise ValueError("Handle detection returned invalid coordinates.")

direction = h1 - h0
direction[2] = 0.0
separation = np.linalg.norm(direction)
if separation < 0.05:
    raise ValueError("The detected handles are too close to distinguish.")
direction /= separation

def sideways_quaternion(inward):
    # Local y points upward; local z points inward toward the pot.
    yaw = np.arctan2(inward[1], inward[0]) + np.pi / 2.0
    c = np.cos(yaw / 2.0) / np.sqrt(2.0)
    s = np.sin(yaw / 2.0) / np.sqrt(2.0)
    return np.array([c, c, s, s])

q0 = sideways_quaternion(direction)
q1 = sideways_quaternion(-direction)

# Use a shared grasp height so both arms lift at the same height.
grasp_height = float((h0[2] + h1[2]) / 2.0)
h0[2] = grasp_height
h1[2] = grasp_height

open_gripper_arm0()
open_gripper_arm1()

pre0 = h0 - 0.10 * direction
pre1 = h1 + 0.10 * direction

goto_pose_both(pre0 + clearance, q0, pre1 + clearance, q1)
goto_pose_both(pre0, q0, pre1, q1)

# Approach both handles horizontally from opposite sides.
for fraction in np.linspace(0.2, 1.0, 5):
    target0 = pre0 + fraction * (h0 - pre0)
    target1 = pre1 + fraction * (h1 - pre1)
    goto_pose_both(target0, q0, target1, q1)

close_gripper_arm0()
close_gripper_arm1()

# Lift together while maintaining orientation and handle spacing.
for height in np.linspace(0.02, 0.16, 8):
    offset = np.array([0.0, 0.0, height])
    goto_pose_both(h0 + offset, q0, h1 + offset, q1)
