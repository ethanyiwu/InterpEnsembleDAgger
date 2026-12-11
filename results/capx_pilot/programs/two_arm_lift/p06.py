import numpy as np

# Raise both arms to improve visibility.
p0, q0 = get_arm0_gripper_pose()
p1, q1 = get_arm1_gripper_pose()
clearance = np.array([0.0, 0.0, 0.10])
goto_pose_both(
    np.asarray(p0) + clearance, np.asarray(q0),
    np.asarray(p1) + clearance, np.asarray(q1),
)

h0 = np.asarray(get_handle0_pos(), dtype=float).reshape(3)
h1 = np.asarray(get_handle1_pos(), dtype=float).reshape(3)
if not (np.isfinite(h0).all() and np.isfinite(h1).all()):
    raise RuntimeError("Handle detection returned invalid coordinates.")

inward0 = h1 - h0
inward0[2] = 0.0
separation = np.linalg.norm(inward0)
if separation < 1e-6:
    raise RuntimeError("Cannot determine the handle approach directions.")
inward0 /= separation
inward1 = -inward0


def sideways_quaternion(direction):
    # Local gripper y points upward; local z points toward the pot.
    yaw = np.arctan2(direction[1], direction[0])
    c = np.cos(yaw / 2.0)
    s = np.sin(yaw / 2.0)
    quaternion = 0.5 * np.array([c - s, c - s, c + s, c + s])
    return quaternion / np.linalg.norm(quaternion)


q0 = sideways_quaternion(inward0)
q1 = sideways_quaternion(inward1)

# Opposite handles share a common grasp height.
grasp0 = h0.copy()
grasp1 = h1.copy()
grasp0[2] = grasp1[2] = (h0[2] + h1[2]) / 2.0

open_gripper_arm0()
open_gripper_arm1()

approach_distance = 0.10
pre0 = grasp0 - approach_distance * inward0
pre1 = grasp1 - approach_distance * inward1
above = np.array([0.0, 0.0, 0.08])

# Stage outside the handles, then approach horizontally.
goto_pose_both(pre0 + above, q0, pre1 + above, q1)
goto_pose_both(pre0, q0, pre1, q1)
for fraction in np.linspace(0.2, 1.0, 5):
    goto_pose_both(
        pre0 + fraction * (grasp0 - pre0), q0,
        pre1 + fraction * (grasp1 - pre1), q1,
    )

close_gripper_arm0()
close_gripper_arm1()

# Lift together while maintaining equal height and fixed handle spacing.
for height in np.linspace(0.01, 0.15, 15):
    lift = np.array([0.0, 0.0, height])
    goto_pose_both(grasp0 + lift, q0, grasp1 + lift, q1)
