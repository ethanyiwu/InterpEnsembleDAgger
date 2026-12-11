import numpy as np
from scipy.spatial.transform import Rotation

def rotation_from_wxyz(q):
    q = np.asarray(q, dtype=float)
    return Rotation.from_quat(q[[1, 2, 3, 0]])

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

# Preserve the full rigid transform from the nut center to the handle grasp.
nut_to_grasp_position = nut_rotation.inv().apply(grasp_position - nut_position)
nut_to_grasp_rotation = nut_rotation.inv() * grasp_rotation

target_grasp_position = (
    block_position + block_rotation.apply(nut_to_grasp_position)
)
target_grasp_rotation = block_rotation * nut_to_grasp_rotation
target_grasp_quaternion = quaternion_wxyz(target_grasp_rotation)

open_gripper()
goto_pose(grasp_position, grasp_quaternion, z_approach=0.10)
close_gripper()

clearance_z = max(
    grasp_position[2], target_grasp_position[2], block_position[2]
) + 0.15

lift_position = grasp_position.copy()
lift_position[2] = clearance_z
goto_pose(lift_position, grasp_quaternion)

hover_position = target_grasp_position.copy()
hover_position[2] = clearance_z
goto_pose(hover_position, target_grasp_quaternion)

goto_pose(
    target_grasp_position,
    target_grasp_quaternion,
    z_approach=0.08,
)
open_gripper()
goto_pose(hover_position, target_grasp_quaternion)
goto_home_joint_position()
