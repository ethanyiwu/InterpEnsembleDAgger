import numpy as np
from scipy.spatial.transform import Rotation

def rotation_from_wxyz(q):
    q = np.asarray(q, dtype=float)
    return Rotation.from_quat(q[[1, 2, 3, 0]])

def quaternion_wxyz(rotation):
    return rotation.as_quat()[[3, 0, 1, 2]]

goto_home_joint_position()
open_gripper()

nut_position, nut_quaternion = get_object_pose(
    "white hollow center of the brown square nut"
)
grasp_position, grasp_quaternion = sample_grasp_pose(
    "extruded handle of the brown square nut"
)
block_position, block_quaternion = get_object_pose("brown square block")

nut_position = np.asarray(nut_position, dtype=float)
grasp_position = np.asarray(grasp_position, dtype=float)
block_position = np.asarray(block_position, dtype=float)

nut_rotation = rotation_from_wxyz(nut_quaternion)
grasp_rotation = rotation_from_wxyz(grasp_quaternion)
block_rotation = rotation_from_wxyz(block_quaternion)

# Fixed gripper pose expressed in the nut-center frame.
relative_position = nut_rotation.inv().apply(grasp_position - nut_position)
relative_rotation = nut_rotation.inv() * grasp_rotation

# Choose the closest equivalent alignment of the square opening.
candidate_nut_rotations = [
    block_rotation * Rotation.from_euler("z", k * np.pi / 2)
    for k in range(4)
]
target_nut_rotation = min(
    candidate_nut_rotations,
    key=lambda r: (
        grasp_rotation.inv() * r * relative_rotation
    ).magnitude(),
)

target_grasp_rotation = target_nut_rotation * relative_rotation
target_grasp_quaternion = quaternion_wxyz(target_grasp_rotation)
target_grasp_position = (
    block_position + target_nut_rotation.apply(relative_position)
)

# Grasp using the sampled end-effector orientation.
goto_pose(grasp_position, grasp_quaternion, z_approach=0.10)
close_gripper()

lift_position = grasp_position + np.array([0.0, 0.0, 0.15])
goto_pose(lift_position, grasp_quaternion)

# Position the opening over the block while retaining the handle offset.
above_position = target_grasp_position + np.array([0.0, 0.0, 0.15])
goto_pose(above_position, target_grasp_quaternion)
goto_pose(
    target_grasp_position,
    target_grasp_quaternion,
    z_approach=0.05,
)

open_gripper()
goto_pose(above_position, target_grasp_quaternion)
goto_home_joint_position()
