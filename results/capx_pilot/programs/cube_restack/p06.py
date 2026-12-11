import numpy as np

red_position, _, red_extent = get_object_pose("red cube", return_bbox_extent=True)
green_position, _, green_extent = get_object_pose("green cube", return_bbox_extent=True)
grasp_position, grasp_quaternion = sample_grasp_pose("red cube")

red_position = np.asarray(red_position, dtype=float)
green_position = np.asarray(green_position, dtype=float)
grasp_position = np.asarray(grasp_position, dtype=float)
grasp_quaternion = np.asarray(grasp_quaternion, dtype=float)

# Preserve the gripper's offset from the cube center throughout placement.
gripper_offset = grasp_position - red_position
placement_center = green_position.copy()
placement_center[2] += (green_extent[2] + red_extent[2]) / 2.0
placement_gripper = placement_center + gripper_offset

open_gripper()
goto_pose(grasp_position, grasp_quaternion, z_approach=0.10)
close_gripper()

lift_position = grasp_position.copy()
lift_position[2] = max(grasp_position[2], placement_gripper[2]) + 0.10
goto_pose(lift_position, grasp_quaternion)

above_placement = placement_gripper.copy()
above_placement[2] = lift_position[2]
goto_pose(above_placement, grasp_quaternion)

# Lower in small increments until the cube's bottom meets the green cube's top.
distance = above_placement[2] - placement_gripper[2]
steps = max(1, int(np.ceil(distance / 0.005)))
for z in np.linspace(above_placement[2], placement_gripper[2], steps + 1)[1:]:
    position = placement_gripper.copy()
    position[2] = z
    goto_pose(position, grasp_quaternion)

open_gripper()
