import numpy as np

red_position, _, red_extent = get_object_pose("red cube", return_bbox_extent=True)
green_position, _, green_extent = get_object_pose("green cube", return_bbox_extent=True)
grasp_position, grasp_quaternion = sample_grasp_pose("red cube")

red_position = np.asarray(red_position, dtype=float)
green_position = np.asarray(green_position, dtype=float)
red_extent = np.asarray(red_extent, dtype=float)
green_extent = np.asarray(green_extent, dtype=float)
grasp_position = np.asarray(grasp_position, dtype=float)

# Preserve the grasp offset and orientation throughout transport and placement.
grasp_offset = grasp_position - red_position
target_cube_position = green_position.copy()
target_cube_position[2] += (green_extent[2] + red_extent[2]) / 2.0
placement_position = target_cube_position + grasp_offset

open_gripper()
goto_pose(grasp_position, grasp_quaternion, z_approach=0.10)
close_gripper()

travel_height = max(grasp_position[2], placement_position[2]) + 0.10
lift_position = grasp_position.copy()
lift_position[2] = travel_height
goto_pose(lift_position, grasp_quaternion)

above_target = placement_position.copy()
above_target[2] = travel_height
goto_pose(above_target, grasp_quaternion)

# Lower to exact surface contact before releasing; never release above the support.
steps = max(1, int(np.ceil((travel_height - placement_position[2]) / 0.002)))
for z in np.linspace(travel_height, placement_position[2], steps + 1)[1:]:
    position = placement_position.copy()
    position[2] = z
    goto_pose(position, grasp_quaternion)

open_gripper()
