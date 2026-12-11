import numpy as np

red_position, _, red_extent = get_object_pose("red cube", return_bbox_extent=True)
green_position, _, green_extent = get_object_pose("green cube", return_bbox_extent=True)
grasp_position, grasp_quaternion = sample_grasp_pose("red cube")

red_position = np.asarray(red_position, dtype=float)
green_position = np.asarray(green_position, dtype=float)
grasp_position = np.asarray(grasp_position, dtype=float)

open_gripper()
goto_pose(grasp_position, grasp_quaternion, z_approach=0.10)
close_gripper()

green_top = green_position[2] + green_extent[2] / 2.0
clearance_center_z = max(
    red_position[2] + 0.10,
    green_top + red_extent[2] / 2.0 + 0.10,
)
lift_position = grasp_position.copy()
lift_position[2] += clearance_center_z - red_position[2]
goto_pose(lift_position, grasp_quaternion)

# Measure the held cube to preserve its actual offset from the gripper.
held_position, _, held_extent = get_object_pose("red cube", return_bbox_extent=True)
green_position, _, green_extent = get_object_pose("green cube", return_bbox_extent=True)

target_center = np.asarray(green_position, dtype=float).copy()
target_center[2] += (green_extent[2] + held_extent[2]) / 2.0
placement_position = lift_position + target_center - np.asarray(held_position, dtype=float)

# Lower until the cube's bottom meets the green cube's top before releasing.
goto_pose(placement_position, grasp_quaternion, z_approach=0.10)
open_gripper()
