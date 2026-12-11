import numpy as np

# Clear the camera view while preserving each gripper's orientation.
p0, q0 = get_arm0_gripper_pose()
p1, q1 = get_arm1_gripper_pose()
clearance = np.array([0.0, 0.0, 0.12])
goto_pose_both(
    np.asarray(p0) + clearance, q0,
    np.asarray(p1) + clearance, q1,
)

h0 = np.asarray(get_handle0_pos(), dtype=float).copy()
h1 = np.asarray(get_handle1_pos(), dtype=float).copy()
if h0.shape != (3,) or h1.shape != (3,):
    raise RuntimeError("Expected a 3D position for each handle.")
if not (np.all(np.isfinite(h0)) and np.all(np.isfinite(h1))):
    raise RuntimeError("Handle detection returned an invalid position.")

inward0 = h1 - h0
inward0[2] = 0.0
separation = np.linalg.norm(inward0)
if separation < 1e-3:
    raise RuntimeError("Cannot determine opposing handle approach directions.")
inward0 /= separation
inward1 = -inward0


def sideways_orientation(inward):
    # Local gripper y points upward; local gripper z points toward the pot.
    theta = np.arctan2(inward[1], inward[0])
    c = np.cos(theta / 2.0)
    s = np.sin(theta / 2.0)
    q = 0.5 * np.array([c - s, c - s, c + s, c + s])
    return q / np.linalg.norm(q)


q0 = sideways_orientation(inward0)
q1 = sideways_orientation(inward1)

# Use a shared grasp height to keep the pot level.
grasp_height = 0.5 * (h0[2] + h1[2])
h0[2] = grasp_height
h1[2] = grasp_height

open_gripper_arm0()
open_gripper_arm1()

outside0 = h0 - 0.10 * inward0
outside1 = h1 - 0.10 * inward1
above = np.array([0.0, 0.0, 0.08])

goto_pose_both(outside0 + above, q0, outside1 + above, q1)
goto_pose_both(outside0, q0, outside1, q1)

# Approach both handles horizontally.
for fraction in np.linspace(0.2, 1.0, 5):
    target0 = outside0 + fraction * (h0 - outside0)
    target1 = outside1 + fraction * (h1 - outside1)
    goto_pose_both(target0, q0, target1, q1)

close_gripper_arm0()
close_gripper_arm1()

# Lift together with identical vertical displacement and fixed orientations.
for height in np.linspace(0.01, 0.15, 15):
    offset = np.array([0.0, 0.0, height])
    goto_pose_both(h0 + offset, q0, h1 + offset, q1)
