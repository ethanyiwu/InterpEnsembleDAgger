import numpy as np

red_position, _, red_extent = get_object_pose("red cube", return_bbox_extent=True)
green_position, _, green_extent = get_object_pose("green cube", return_bbox_extent=True)
grasp_position, grasp_quaternion = sample_grasp_pose("red cube")

red_position = np.asarray(red_position, dtype=float)
green_position = np.asarray(green_position, dtype=float)
grasp_position = np.asarray(grasp_position, dtype=float)
grasp_quaternion = np.asarray(grasp_quaternion, dtype=float)

# Preserve the offset between the gripper and the cube's center.
gripper_offset = grasp_position - red_position
target_center = green_position.copy()
target_center[2] += (green_extent[2] + red_extent[2]) / 2.0
placement_position = target_center + gripper_offset

open_gripper()
goto_pose(grasp_position, grasp_quaternion, z_approach=0.10)
close_gripper()

safe_height = max(grasp_position[2], placement_position[2]) + 0.10
lift_position = grasp_position.copy()
lift_position[2] = safe_height
goto_pose(lift_position, grasp_quaternion)

hover_position = placement_position.copy()
hover_position[2] = safe_height
goto_pose(hover_position, grasp_quaternion)

# Lower to the exact supported height before releasing.
steps = max(1, int(np.ceil((safe_height - placement_position[2]) / 0.002)))
for height in np.linspace(safe_height, placement_position[2], steps + 1)[1:]:
    next_position = placement_position.copy()
    next_position[2] = height
    goto_pose(next_position, grasp_quaternion)

open_gripper()
