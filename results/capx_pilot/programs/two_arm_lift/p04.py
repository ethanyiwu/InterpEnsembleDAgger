import numpy as np


def sideways_orientation(inward):
    z_axis = np.asarray(inward, dtype=float).copy()
    z_axis[2] = 0.0
    length = np.linalg.norm(z_axis)
    if length < 1e-6:
        raise RuntimeError("Cannot determine a sideways approach from handle positions.")
    z_axis /= length

    y_axis = np.array([0.0, 0.0, 1.0])
    x_axis = np.cross(y_axis, z_axis)
    rotation = np.column_stack((x_axis, y_axis, z_axis))

    # Extract a WXYZ quaternion from the rotation matrix.
    r = rotation
    matrix = np.array([
        [np.trace(r), r[2, 1] - r[1, 2], r[0, 2] - r[2, 0], r[1, 0] - r[0, 1]],
        [r[2, 1] - r[1, 2], r[0, 0] - r[1, 1] - r[2, 2], r[0, 1] + r[1, 0], r[0, 2] + r[2, 0]],
        [r[0, 2] - r[2, 0], r[0, 1] + r[1, 0], r[1, 1] - r[0, 0] - r[2, 2], r[1, 2] + r[2, 1]],
        [r[1, 0] - r[0, 1], r[0, 2] + r[2, 0], r[1, 2] + r[2, 1], r[2, 2] - r[0, 0] - r[1, 1]],
    ])
    _, eigenvectors = np.linalg.eigh(matrix)
    quaternion = eigenvectors[:, -1]
    if quaternion[0] < 0:
        quaternion = -quaternion
    return quaternion / np.linalg.norm(quaternion), z_axis


# Raise both grippers before detecting the handles.
position0, orientation0 = get_arm0_gripper_pose()
position1, orientation1 = get_arm1_gripper_pose()
clearance = np.array([0.0, 0.0, 0.10])
goto_pose_both(
    np.asarray(position0, dtype=float) + clearance, orientation0,
    np.asarray(position1, dtype=float) + clearance, orientation1,
)

handle0 = np.asarray(get_handle0_pos(), dtype=float).copy()
handle1 = np.asarray(get_handle1_pos(), dtype=float).copy()
if (
    handle0.shape != (3,)
    or handle1.shape != (3,)
    or not np.all(np.isfinite(handle0))
    or not np.all(np.isfinite(handle1))
):
    raise RuntimeError("Handle detection returned invalid positions.")

quaternion0, inward0 = sideways_orientation(handle1 - handle0)
quaternion1, inward1 = sideways_orientation(handle0 - handle1)

# The opposing handles of the level pot share a grasp height.
grasp_height = float((handle0[2] + handle1[2]) / 2.0)
handle0[2] = grasp_height
handle1[2] = grasp_height

open_gripper_arm0()
open_gripper_arm1()

# Move outside each handle, then descend before approaching horizontally.
pregrasp0 = handle0 - 0.10 * inward0
pregrasp1 = handle1 - 0.10 * inward1
goto_pose_both(
    pregrasp0 + clearance, quaternion0,
    pregrasp1 + clearance, quaternion1,
)
goto_pose_both(pregrasp0, quaternion0, pregrasp1, quaternion1)

for fraction in np.linspace(0.2, 1.0, 5):
    goto_pose_both(
        pregrasp0 + fraction * (handle0 - pregrasp0), quaternion0,
        pregrasp1 + fraction * (handle1 - pregrasp1), quaternion1,
    )

close_gripper_arm0()
close_gripper_arm1()

# Lift together while preserving the handle spacing and equal height.
for height in np.linspace(0.01, 0.15, 15):
    lift = np.array([0.0, 0.0, height])
    goto_pose_both(
        handle0 + lift, quaternion0,
        handle1 + lift, quaternion1,
    )
