import numpy as np

# Rotate the hammer so its handle points toward Arm 1 along +X.
# Opposing downward grippers can then grasp separate handle sections.
Q0_PICK = np.array([0.0, 1.0, 1.0, 0.0]) / np.sqrt(2.0)
Q1 = np.array([0.0, 0.0, 1.0, 0.0])

GRASP_OFFSET = 0.055
MIN_SEPARATION = 0.10
STEP = 0.02

positions = {}
orientations = {}
commands = {0: goto_pose_arm0, 1: goto_pose_arm1}


def hammer_position():
    position, _ = get_hammer_pose()
    position = np.asarray(position, dtype=float).copy()
    if position.shape != (3,) or not np.all(np.isfinite(position)):
        raise RuntimeError("Invalid hammer position.")
    return position


def move(arm, target):
    target = np.asarray(target, dtype=float)
    start = positions[arm].copy()
    count = max(1, int(np.ceil(np.linalg.norm(target - start) / STEP)))
    other = 1 - arm

    for fraction in np.linspace(0.0, 1.0, count + 1)[1:]:
        waypoint = start + fraction * (target - start)
        if other in positions:
            if np.linalg.norm(waypoint - positions[other]) < MIN_SEPARATION:
                raise RuntimeError("Waypoint violates gripper separation.")
        commands[arm](waypoint.copy(), orientations[arm].copy())
        positions[arm] = waypoint.copy()


def move_axis(arm, axis, value):
    target = positions[arm].copy()
    target[axis] = value
    move(arm, target)


def yawed_pick_quaternion(angle):
    # Left-multiply Q0_PICK by a world-Z rotation, using WXYZ ordering.
    c = np.cos(angle / 2.0)
    s = np.sin(angle / 2.0)
    a = 1.0 / np.sqrt(2.0)
    return np.array([0.0, a * (c - s), a * (c + s), 0.0])


def main():
    initial = hammer_position()
    clearance_z = max(0.40, initial[2] + 0.24)

    open_gripper_arm1()
    open_gripper_arm0()

    # Establish separated overhead staging poses using the supplied starts.
    positions[1] = np.array([1.18, 0.0, clearance_z])
    orientations[1] = Q1.copy()
    goto_pose_arm1(positions[1].copy(), orientations[1].copy())

    positions[0] = np.array([0.44, 0.0, clearance_z])
    orientations[0] = Q0_PICK.copy()
    goto_pose_arm0(positions[0].copy(), orientations[0].copy())

    # Grip near the head end of the handle, leaving its far end available.
    pickup = initial + np.array([0.0, -GRASP_OFFSET, 0.0])
    move_axis(0, 1, pickup[1])
    move_axis(0, 0, pickup[0])
    move_axis(0, 2, pickup[2])
    close_gripper_arm0()

    # Lift vertically before rotating or entering the central gap.
    move_axis(0, 2, clearance_z)
    lifted = hammer_position()
    expected = initial + np.array([0.0, 0.0, clearance_z - pickup[2]])
    if np.linalg.norm(lifted - expected) > 0.025:
        raise RuntimeError("Pickup was not verified; transfer stopped.")

    # Rotate in place in small increments: handle +Y becomes handle +X.
    for angle in np.linspace(0.0, -np.pi / 2.0, 19)[1:]:
        quaternion = yawed_pick_quaternion(angle)
        goto_pose_arm0(positions[0].copy(), quaternion)
        orientations[0] = quaternion.copy()

    rotated = hammer_position()
    held_offset = rotated - positions[0]
    if np.linalg.norm(held_offset - np.array([GRASP_OFFSET, 0.0, 0.0])) > 0.02:
        raise RuntimeError("Hammer orientation or grasp shifted unexpectedly.")

    # The nominal initial gripper midpoint is (0.81, 0).
    handover_center = np.array([0.81, 0.0, 0.175])
    donor_target = handover_center - held_offset
    receiver_target = handover_center + np.array([GRASP_OFFSET, 0.0, 0.0])

    if np.linalg.norm(donor_target[:2] - receiver_target[:2]) < MIN_SEPARATION:
        raise RuntimeError("Insufficient clearance between handle grasps.")

    # Translate overhead, then lower vertically into the handover region.
    move_axis(0, 1, donor_target[1])
    move_axis(0, 0, donor_target[0])
    move_axis(0, 2, donor_target[2])

    actual = hammer_position()
    if np.linalg.norm(actual - handover_center) > 0.012:
        raise RuntimeError("Hammer did not reach the handover position.")
    if not 0.15 <= actual[2] <= 0.20:
        raise RuntimeError("Hammer is outside the required handover height.")

    # Arm 1 approaches the exposed handle from above, with 11 cm nominal
    # horizontal separation from Arm 0 throughout the descent.
    receiver_target = actual + np.array([GRASP_OFFSET, 0.0, 0.0])
    move_axis(1, 1, receiver_target[1])
    move_axis(1, 0, receiver_target[0])
    move_axis(1, 2, receiver_target[2])
    close_gripper_arm1()

    before_release = hammer_position()
    if np.linalg.norm(before_release - actual) > 0.012:
        raise RuntimeError("Hammer moved during the receiving grasp.")
    if not 0.15 <= before_release[2] <= 0.20:
        raise RuntimeError("Handover height changed unexpectedly.")

    # Release only after Arm 1 has closed. Withdraw vertically so the open
    # donor fingers do not slide into the hammer head.
    open_gripper_arm0()
    move_axis(0, 2, clearance_z)
    move_axis(0, 0, 0.44)

    # A small receiving lift checks retention while keeping the hammer
    # inside the required height interval.
    before_lift = hammer_position()
    move_axis(1, 2, positions[1][2] + 0.01)
    final = hammer_position()
    if not 0.15 <= final[2] <= 0.20:
        raise RuntimeError("Final hammer height is outside the success interval.")
    if np.linalg.norm(final - (before_lift + np.array([0.0, 0.0, 0.01]))) > 0.008:
        raise RuntimeError("Arm 1 retention could not be verified.")


main()
