import numpy as np

p0, q0 = get_arm0_gripper_pose()
p1, q1 = get_arm1_gripper_pose()

# Raise both arms to improve visibility before detecting the handles.
clearance = np.array([0.0, 0.0, 0.10])
goto_pose_both(np.asarray(p0) + clearance, q0,
               np.asarray(p1) + clearance, q1)

h0 = np.asarray(get_handle0_pos(), dtype=float).reshape(3).copy()
h1 = np.asarray(get_handle1_pos(), dtype=float).reshape(3).copy()
if not np.all(np.isfinite(np.concatenate((h0, h1)))):
    raise ValueError("Handle detection returned invalid coordinates.")

inward0 = h1 - h0
inward0[2] = 0.0
separation = np.linalg.norm(inward0)
if separation < 1e-6:
    raise ValueError("Cannot determine the handles' horizontal approach directions.")
inward0 /= separation
inward1 = -inward0


def sideways_quaternion(direction):
    # Local gripper y points upward; local z points toward the pot.
    yaw = np.arctan2(direction[1], direction[0]) + np.pi / 2.0
    c = np.cos(yaw / 2.0) / np.sqrt(2.0)
    s = np.sin(yaw / 2.0) / np.sqrt(2.0)
    return np.array([c, c, s, s])


q0 = sideways_quaternion(inward0)
q1 = sideways_quaternion(inward1)

open_gripper_arm0()
open_gripper_arm1()

# Approach each handle from outside the pot.
pre0 = h0 - 0.10 * inward0
pre1 = h1 - 0.10 * inward1
above = np.array([0.0, 0.0, 0.08])

goto_pose_both(pre0 + above, q0, pre1 + above, q1)
goto_pose_both(pre0, q0, pre1, q1)

for fraction in np.linspace(0.0, 1.0, 11)[1:]:
    goto_pose_both(
        pre0 + fraction * (h0 - pre0), q0,
        pre1 + fraction * (h1 - pre1), q1,
    )

# Secure both handles before moving either arm upward.
close_gripper_arm0()
close_gripper_arm1()

p0, q0 = get_arm0_gripper_pose()
p1, q1 = get_arm1_gripper_pose()
p0 = np.asarray(p0, dtype=float).copy()
p1 = np.asarray(p1, dtype=float).copy()

# Lift together in small increments, ending at a shared height.
target_height = max(p0[2], p1[2]) + 0.15
for fraction in np.linspace(0.0, 1.0, 31)[1:]:
    lift0 = p0.copy()
    lift1 = p1.copy()
    lift0[2] += fraction * (target_height - p0[2])
    lift1[2] += fraction * (target_height - p1[2])
    goto_pose_both(lift0, q0, lift1, q1)
