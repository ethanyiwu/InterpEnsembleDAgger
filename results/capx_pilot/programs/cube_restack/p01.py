import numpy as np

red_position, _, red_extent = get_object_pose("red cube", return_bbox_extent=True)
green_position, _, green_extent = get_object_pose("green cube", return_bbox_extent=True)
grasp_position, grasp_quaternion = sample_grasp_pose("red cube")

red_position = np.asarray(red_position, dtype=float)
green_position = np.asarray(green_position, dtype=float)
grasp_position = np.asarray(grasp_position, dtype=float)
grasp_offset = grasp_position - red_position

# Align the red cube's bottom exactly with the green cube's top.
placed_red_center = green_position.copy()
placed_red_center[2] += (green_extent[2] + red_extent[2]) / 2.0
placement_position = placed_red_center + grasp_offset

open_gripper()
goto_pose(grasp_position, grasp_quaternion, z_approach=0.10)
close_gripper()

clearance_z = max(grasp_position[2], placement_position[2]) + 0.10
lift_position = grasp_position.copy()
lift_position[2] = clearance_z
goto_pose(lift_position, grasp_quaternion)

hover_position = placement_position.copy()
hover_position[2] = clearance_z
goto_pose(hover_position, grasp_quaternion)

# Lower fully onto the supporting cube before releasing.
goto_pose(placement_position, grasp_quaternion)
open_gripper()
