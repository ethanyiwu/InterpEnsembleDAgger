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

grasp_offset = grasp_position - red_position
green_top = green_position[2] + green_extent[2] / 2.0
lift_position = grasp_position.copy()
lift_position[2] = max(
    grasp_position[2] + 0.10,
    green_top + red_extent[2] / 2.0 + grasp_offset[2] + 0.10,
)
goto_pose(lift_position, grasp_quaternion)

# Measure the held cube to account for its actual offset from the gripper.
held_position, _, held_extent = get_object_pose("red cube", return_bbox_extent=True)
grasp_offset = lift_position - np.asarray(held_position, dtype=float)
green_position, _, green_extent = get_object_pose("green cube", return_bbox_extent=True)
green_position = np.asarray(green_position, dtype=float)

target_center = green_position.copy()
target_center[2] += green_extent[2] / 2.0 + held_extent[2] / 2.0
placement_position = target_center + grasp_offset

above_position = placement_position.copy()
above_position[2] = max(lift_position[2], placement_position[2] + 0.10)
goto_pose(above_position, grasp_quaternion)

near_position = placement_position + np.array([0.0, 0.0, 0.02])
goto_pose(near_position, grasp_quaternion)

# Lower to exact surface contact before releasing.
for clearance in np.linspace(0.019, 0.0, 20):
    goto_pose(
        placement_position + np.array([0.0, 0.0, clearance]),
        grasp_quaternion,
    )

open_gripper()
