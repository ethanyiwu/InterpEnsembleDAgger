import numpy as np

# Raise both grippers to improve visibility.
position0, orientation0 = get_arm0_gripper_pose()
position1, orientation1 = get_arm1_gripper_pose()
clearance = np.array([0.0, 0.0, 0.08])
goto_pose_both(
    np.asarray(position0) + clearance, orientation0,
    np.asarray(position1) + clearance, orientation1,
)

handle0 = np.asarray(get_handle0_pos(), dtype=float).copy()
handle1 = np.asarray(get_handle1_pos(), dtype=float).copy()
if (
    handle0.shape != (3,)
    or handle1.shape != (3,)
    or not np.all(np.isfinite(handle0))
    or not np.all(np.isfinite(handle1))
):
    raise ValueError("Handle detection returned invalid positions.")

inward0 = handle1 - handle0
inward0[2] = 0.0
separation = np.linalg.norm(inward0)
if separation < 0.05:
    raise ValueError("Handle detections are too close for opposing grasps.")
inward0 /= separation
inward1 = -inward0


def sideways_orientation(direction):
    # Local gripper z points inward; local gripper y points upward.
    angle = 0.5 * (
        np.arctan2(direction[1], direction[0]) + np.pi / 2.0
    )
    c, s = np.cos(angle), np.sin(angle)
    return np.array([c, c, s, s]) / np.sqrt(2.0)


orientation0 = sideways_orientation(inward0)
orientation1 = sideways_orientation(inward1)

# Use a common height to keep the pot level.
grasp_height = 0.5 * (handle0[2] + handle1[2])
grasp0 = handle0.copy()
grasp1 = handle1.copy()
grasp0[2] = grasp1[2] = grasp_height

pregrasp0 = grasp0 - 0.10 * inward0
pregrasp1 = grasp1 - 0.10 * inward1

open_gripper_arm0()
open_gripper_arm1()

goto_pose_both(
    pregrasp0 + clearance, orientation0,
    pregrasp1 + clearance, orientation1,
)
goto_pose_both(pregrasp0, orientation0, pregrasp1, orientation1)

# Approach horizontally from opposite sides.
goto_pose_both(grasp0, orientation0, grasp1, orientation1)
close_gripper_arm0()
close_gripper_arm1()

# Lift both handles together while maintaining equal heights.
for height in np.linspace(0.01, 0.15, 15):
    offset = np.array([0.0, 0.0, height])
    goto_pose_both(
        grasp0 + offset, orientation0,
        grasp1 + offset, orientation1,
    )
