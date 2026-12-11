import numpy as np

red_pos, _, red_extent = get_object_pose("red cube", return_bbox_extent=True)
green_pos, _, green_extent = get_object_pose("green cube", return_bbox_extent=True)
grasp_pos, grasp_quat = sample_grasp_pose("red cube")

red_pos = np.asarray(red_pos, dtype=float)
green_pos = np.asarray(green_pos, dtype=float)
grasp_pos = np.asarray(grasp_pos, dtype=float)
grasp_quat = np.asarray(grasp_quat, dtype=float)

open_gripper()
goto_pose(grasp_pos, grasp_quat, z_approach=0.10)
close_gripper()

# Lift high enough for the red cube's bottom to clear the green cube.
green_top = green_pos[2] + green_extent[2] / 2.0
lift_distance = max(
    0.15,
    green_top + red_extent[2] / 2.0 + 0.10 - red_pos[2],
)
lift_pos = grasp_pos + np.array([0.0, 0.0, lift_distance])
goto_pose(lift_pos, grasp_quat)

# Measure the held cube to preserve its actual offset from the gripper.
held_pos, _, held_extent = get_object_pose("red cube", return_bbox_extent=True)
green_pos, _, green_extent = get_object_pose("green cube", return_bbox_extent=True)
gripper_offset = lift_pos - np.asarray(held_pos, dtype=float)

target_center = np.asarray(green_pos, dtype=float).copy()
target_center[2] += (green_extent[2] + held_extent[2]) / 2.0
placement_pos = target_center + gripper_offset

# Lower until the cube's bottom meets the supporting cube's top.
goto_pose(placement_pos, grasp_quat, z_approach=0.10)
open_gripper()
