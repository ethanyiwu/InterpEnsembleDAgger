import numpy as np
from scipy.spatial.transform import Rotation

def rotation_from_wxyz(q):
    q = np.asarray(q, dtype=float)
    return Rotation.from_quat(q[[1, 2, 3, 0]]).as_matrix()

def wxyz_from_rotation(R):
    q = Rotation.from_matrix(R).as_quat()
    return q[[3, 0, 1, 2]]

open_gripper()
goto_home_joint_position()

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

R_nut = rotation_from_wxyz(nut_quaternion)
R_grasp = rotation_from_wxyz(grasp_quaternion)
R_target = rotation_from_wxyz(block_quaternion)

# Preserve the rigid transform from the nut center to the handle grasp.
nut_to_grasp_position = R_nut.T @ (grasp_position - nut_position)
nut_to_grasp_rotation = R_nut.T @ R_grasp

target_grasp_position = block_position + R_target @ nut_to_grasp_position
target_grasp_quaternion = wxyz_from_rotation(
    R_target @ nut_to_grasp_rotation
)

goto_pose(grasp_position, grasp_quaternion, z_approach=0.10)
close_gripper()

clearance_z = max(
    grasp_position[2], target_grasp_position[2],
    nut_position[2], block_position[2]
) + 0.20

lift_position = grasp_position.copy()
lift_position[2] = clearance_z
goto_pose(lift_position, grasp_quaternion)

aligned_position = target_grasp_position.copy()
aligned_position[2] = clearance_z
goto_pose(aligned_position, target_grasp_quaternion)

for height in (0.10, 0.05, 0.025, 0.01, 0.0):
    insertion_position = target_grasp_position + np.array([0.0, 0.0, height])
    goto_pose(insertion_position, target_grasp_quaternion)

open_gripper()
goto_pose(
    target_grasp_position + np.array([0.0, 0.0, 0.15]),
    target_grasp_quaternion,
)
goto_home_joint_position()
