import numpy as np
from scipy.spatial.transform import Rotation

def rotation_from_wxyz(q):
    q = np.asarray(q, dtype=float)
    return Rotation.from_quat(q[[1, 2, 3, 0]]).as_matrix()

def wxyz_from_rotation(r):
    q = Rotation.from_matrix(r).as_quat()
    return q[[3, 0, 1, 2]]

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

# Preserve the full rigid transform from the nut center to the gripper.
nut_to_gripper_position = nut_rotation.T @ (grasp_position - nut_position)
nut_to_gripper_rotation = nut_rotation.T @ grasp_rotation

target_gripper_rotation = block_rotation @ nut_to_gripper_rotation
target_gripper_quaternion = wxyz_from_rotation(target_gripper_rotation)

def gripper_position_for_nut_center(center):
    return center + block_rotation @ nut_to_gripper_position

open_gripper()
goto_pose(grasp_position, grasp_quaternion, z_approach=0.10)
close_gripper()

clearance_z = max(nut_position[2], block_position[2]) + 0.15
lift_distance = clearance_z - nut_position[2]
goto_pose(
    grasp_position + np.array([0.0, 0.0, lift_distance]),
    grasp_quaternion,
)

approach_center = block_position.copy()
approach_center[2] = clearance_z
goto_pose(
    gripper_position_for_nut_center(approach_center),
    target_gripper_quaternion,
)

# Lower the nut vertically while maintaining center alignment and orientation.
steps = max(1, int(np.ceil((clearance_z - block_position[2]) / 0.01)))
for height in np.linspace(clearance_z, block_position[2], steps + 1)[1:]:
    center = block_position.copy()
    center[2] = height
    goto_pose(
        gripper_position_for_nut_center(center),
        target_gripper_quaternion,
    )

open_gripper()
goto_pose(
    gripper_position_for_nut_center(block_position) + np.array([0.0, 0.0, 0.15]),
    target_gripper_quaternion,
)
goto_home_joint_position()
