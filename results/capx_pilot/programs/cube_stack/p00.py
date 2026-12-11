import numpy as np

red_center, _, red_extent = get_object_pose("red cube", return_bbox_extent=True)
green_center, _, green_extent = get_object_pose("green cube", return_bbox_extent=True)
grasp_position, grasp_quaternion = sample_grasp_pose("red cube")

grasp_position = np.array(grasp_position, dtype=float)
grasp_offset = grasp_position - np.asarray(red_center)

place_z = green_center[2] + green_extent[2] / 2 + red_extent[2] / 2
place_position = np.array([green_center[0], green_center[1], place_z]) + grasp_offset

open_gripper()
goto_pose(grasp_position, grasp_quaternion, z_approach=0.1)
close_gripper()

safe_z = max(grasp_position[2] + 0.2, place_position[2] + 0.2)
lift_position = grasp_position.copy()
lift_position[2] = safe_z
goto_pose(lift_position, grasp_quaternion)

transit_position = place_position.copy()
transit_position[2] = safe_z
goto_pose(transit_position, grasp_quaternion)

goto_pose(place_position, grasp_quaternion, z_approach=0.1)
open_gripper()

retreat_position = place_position.copy()
retreat_position[2] += 0.1
goto_pose(retreat_position, grasp_quaternion)
