import numpy as np

# Raise both grippers before detecting the handles.
p0, q0 = get_arm0_gripper_pose()
p1, q1 = get_arm1_gripper_pose()
clearance = np.array([0.0, 0.0, 0.08])
goto_pose_both(
    np.asarray(p0) + clearance, q0,
    np.asarray(p1) + clearance, q1,
)

h0 = np.asarray(get_handle0_pos(), dtype=float).copy()
h1 = np.asarray(get_handle1_pos(), dtype=float).copy()
if any(h.shape != (3,) or not np.all(np.isfinite(h)) for h in (h0, h1)):
    raise ValueError("Handle positions must be finite XYZ coordinates.")

direction0 = h1 - h0
direction0[2] = 0.0
separation = np.linalg.norm(direction0)
if separation < 1e-6:
    raise ValueError("Cannot determine the sideways approach directions.")
direction0 /= separation
direction1 = -direction0


def sideways_quaternion(direction):
    # Local gripper z points inward; local gripper y points vertically up.
    yaw = np.arctan2(direction[1], direction[0]) + np.pi / 2.0
    c = np.cos(yaw / 2.0)
    s = np.sin(yaw / 2.0)
    return np.array([c, c, s, s]) / np.sqrt(2.0)


q0 = sideways_quaternion(direction0)
q1 = sideways_quaternion(direction1)

open_gripper_arm0()
open_gripper_arm1()

# Approach each handle horizontally from outside the pot.
approach_distance = 0.10
pre0 = h0 - approach_distance * direction0
pre1 = h1 - approach_distance * direction1
goto_pose_both(pre0, q0, pre1, q1)

for fraction in np.linspace(0.2, 1.0, 5):
    goto_pose_both(
        pre0 + fraction * (h0 - pre0), q0,
        pre1 + fraction * (h1 - pre1), q1,
    )

close_gripper_arm0()
close_gripper_arm1()

# Lift together in small coordinated steps to a shared final height.
target_height = max(h0[2], h1[2]) + 0.15
for fraction in np.linspace(1.0 / 15.0, 1.0, 15):
    lifted0 = h0.copy()
    lifted1 = h1.copy()
    lifted0[2] += fraction * (target_height - h0[2])
    lifted1[2] += fraction * (target_height - h1[2])
    goto_pose_both(lifted0, q0, lifted1, q1)
