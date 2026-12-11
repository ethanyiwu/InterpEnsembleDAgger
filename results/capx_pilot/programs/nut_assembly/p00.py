import numpy as np
from scipy.spatial.transform import Rotation

def rotation_from_wxyz(q):
    return Rotation.from_quat(np.asarray(q, dtype=float)[[1, 2, 3, 0]])

def quaternion_wxyz(rotation):
    return rotation.as_quat()[[3, 0, 1, 2]]

nut_position, nut_quaternion = get_object_pose(
    "white hollow center of the brown square nut"
)
block_position, block_quaternion = get_object_pose("brown square block")
grasp_position, grasp_quaternion = sample_grasp_pose(
    "extruded handle of the brown square nut"
)

nut_position = np.asarray(nut_position, dtype=float)
block_position = np.asarray(block_position, dtype=float)
grasp_position = np.asarray(grasp_position, dtype=float)

nut_rotation = rotation_from_wxyz(nut_quaternion)
block_rotation = rotation_from_wxyz(block_quaternion)
grasp_rotation = rotation_from_wxyz(grasp_quaternion)

# Preserve the complete rigid transform from the handle grasp to the hole.
hole_in_gripper = grasp_rotation.inv().apply(nut_position - grasp_position)
hole_rotation_in_gripper = grasp_rotation.inv() * nut_rotation

open_gripper()
goto_pose(grasp_position, grasp_quaternion, z_approach=0.10)
close_gripper()

lift_position = grasp_position + np.array([0.0, 0.0, 0.15])
goto_pose(lift_position, grasp_quaternion)

# Square symmetry permits choosing the aligned orientation with least rotation.
candidates = [
    block_rotation * Rotation.from_euler("z", k * np.pi / 2)
    for k in range(4)
]
target_hole_rotation = min(
    candidates,
    key=lambda rotation: (rotation * nut_rotation.inv()).magnitude(),
)
target_gripper_rotation = (
    target_hole_rotation * hole_rotation_in_gripper.inv()
)
target_gripper_quaternion = quaternion_wxyz(target_gripper_rotation)
target_gripper_position = (
    block_position - target_gripper_rotation.apply(hole_in_gripper)
)

hover_position = target_gripper_position + np.array([0.0, 0.0, 0.15])
clearance_height = max(lift_position[2], hover_position[2])
goto_pose(
    np.array([lift_position[0], lift_position[1], clearance_height]),
    grasp_quaternion,
)
goto_pose(
    np.array([hover_position[0], hover_position[1], clearance_height]),
    target_gripper_quaternion,
)
goto_pose(hover_position, target_gripper_quaternion)

for height in np.linspace(0.12, 0.0, 13):
    goto_pose(
        target_gripper_position + np.array([0.0, 0.0, height]),
        target_gripper_quaternion,
    )

open_gripper()
goto_pose(hover_position, target_gripper_quaternion)
goto_home_joint_position()
