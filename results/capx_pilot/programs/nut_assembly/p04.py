import numpy as np
from scipy.spatial.transform import Rotation

def pose_matrix(position, quaternion_wxyz):
    transform = np.eye(4)
    transform[:3, :3] = Rotation.from_quat(
        np.asarray(quaternion_wxyz)[[1, 2, 3, 0]]
    ).as_matrix()
    transform[:3, 3] = position
    return transform

def move_to_transform(transform, z_approach=0.0):
    quaternion_xyzw = Rotation.from_matrix(transform[:3, :3]).as_quat()
    goto_pose(
        transform[:3, 3].copy(),
        quaternion_xyzw[[3, 0, 1, 2]],
        z_approach=z_approach,
    )

open_gripper()

nut_position, nut_quaternion = get_object_pose(
    "white hollow center of the brown square nut"
)
block_position, block_quaternion = get_object_pose("brown square block")
grasp_position, grasp_quaternion = sample_grasp_pose(
    "extruded handle of the brown square nut"
)

world_from_nut = pose_matrix(nut_position, nut_quaternion)
world_from_gripper = pose_matrix(grasp_position, grasp_quaternion)
world_from_block = pose_matrix(block_position, block_quaternion)

# Preserve the full rigid offset between the handle grasp and hollow center.
gripper_from_nut = np.linalg.inv(world_from_gripper) @ world_from_nut

goto_pose(grasp_position, grasp_quaternion, z_approach=0.10)
close_gripper()

lifted_gripper = world_from_gripper.copy()
lifted_gripper[2, 3] += 0.15
move_to_transform(lifted_gripper)

# Align the hollow center with the block while retaining the handle offset.
target_world_from_nut = world_from_block.copy()
target_world_from_gripper = (
    target_world_from_nut @ np.linalg.inv(gripper_from_nut)
)
move_to_transform(target_world_from_gripper, z_approach=0.15)

open_gripper()

retracted_gripper = target_world_from_gripper.copy()
retracted_gripper[2, 3] += 0.15
move_to_transform(retracted_gripper)
goto_home_joint_position()
