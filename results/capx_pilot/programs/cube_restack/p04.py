import numpy as np

red_position, _, red_extent = get_object_pose("red cube", return_bbox_extent=True)
green_position, _, green_extent = get_object_pose("green cube", return_bbox_extent=True)
grasp_position, grasp_quaternion = sample_grasp_pose("red cube")

red_position = np.asarray(red_position, dtype=float)
green_position = np.asarray(green_position, dtype=float)
grasp_position = np.asarray(grasp_position, dtype=float)
grasp_offset = grasp_position - red_position

# Place the red cube's bottom exactly on the green cube's top.
placement_center = green_position.copy()
placement_center[2] += 0.5 * (green_extent[2] + red_extent[2])
placement_gripper = placement_center + grasp_offset

# Keep the held cube above both its starting and final positions during transfer.
transfer_center_z = max(red_position[2], placement_center[2]) + 0.10

open_gripper()
goto_pose(grasp_position, grasp_quaternion, z_approach=0.10)
close_gripper()

lift_position = grasp_position.copy()
lift_position[2] = transfer_center_z + grasp_offset[2]
goto_pose(lift_position, grasp_quaternion)

above_placement = placement_gripper.copy()
above_placement[2] = lift_position[2]
goto_pose(above_placement, grasp_quaternion)

# Lower fully onto the support before releasing.
goto_pose(placement_gripper, grasp_quaternion)
open_gripper()
