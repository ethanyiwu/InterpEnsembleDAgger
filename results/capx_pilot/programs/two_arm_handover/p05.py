import numpy as np


def unit_quaternion(q):
    q = np.asarray(q, dtype=float)
    return q / np.linalg.norm(q)


Q0_PICK = unit_quaternion([0.0, 0.707, 0.707, 0.0])
Q0_GIVE = unit_quaternion([0.0, 1.0, 0.0, 0.0])
Q1_TAKE = unit_quaternion([0.0, 0.0, 1.0, 0.0])


def translate(goto, start, target, quaternion, step=0.015):
    start = np.asarray(start, dtype=float)
    target = np.asarray(target, dtype=float)
    count = max(1, int(np.ceil(np.linalg.norm(target - start) / step)))
    for fraction in np.linspace(0.0, 1.0, count + 1)[1:]:
        goto(start + fraction * (target - start), quaternion)
    return target.copy()


def rotate_in_place(goto, position, start_q, target_q):
    start_q = unit_quaternion(start_q)
    target_q = unit_quaternion(target_q)
    dot = float(np.dot(start_q, target_q))
    if dot < 0.0:
        target_q = -target_q
        dot = -dot

    angle = np.arccos(np.clip(dot, -1.0, 1.0))
    count = max(1, int(np.ceil(2.0 * angle / np.deg2rad(7.5))))
    for fraction in np.linspace(0.0, 1.0, count + 1)[1:]:
        if angle < 1e-8:
            q = target_q
        else:
            q = (
                np.sin((1.0 - fraction) * angle) * start_q
                + np.sin(fraction * angle) * target_q
            ) / np.sin(angle)
        goto(position, unit_quaternion(q))


def hammer_position():
    position, _ = get_hammer_pose()
    position = np.asarray(position, dtype=float).copy()
    if position.shape != (3,) or not np.all(np.isfinite(position)):
        raise RuntimeError("Invalid hammer position; stopping motion.")
    return position


def main():
    initial_hammer = hammer_position()
    clearance_z = max(0.38, float(initial_hammer[2]) + 0.22)

    # Actual gripper poses are unavailable. Use the supplied approximate
    # starting XY positions only to initialize separated overhead poses.
    p1 = np.array([1.18, 0.0, clearance_z])
    p0 = np.array([0.44, 0.0, clearance_z])
    handover_center = np.array([0.81, 0.0, 0.175])

    open_gripper_arm0()
    open_gripper_arm1()
    goto_pose_arm1(p1, Q1_TAKE)
    goto_pose_arm0(p0, Q0_PICK)

    # Both grasp sites lie inside even the shortest 15 cm handle.
    # Their nominal separation is 11 cm, exceeding the 8 cm minimum.
    grasp_offset = 0.055
    pickup = initial_hammer + np.array([0.0, -grasp_offset, 0.0])

    overhead = pickup.copy()
    overhead[2] = clearance_z
    p0 = translate(goto_pose_arm0, p0, overhead, Q0_PICK)
    p0 = translate(goto_pose_arm0, p0, pickup, Q0_PICK)
    close_gripper_arm0()

    lifted = p0.copy()
    lifted[2] = clearance_z
    p0 = translate(goto_pose_arm0, p0, lifted, Q0_PICK)

    expected_center = initial_hammer + np.array(
        [0.0, 0.0, clearance_z - pickup[2]]
    )
    if np.linalg.norm(hammer_position() - expected_center) > 0.025:
        raise RuntimeError("Pickup did not track the gripper; stopping before transfer.")

    # Rotate separately at clearance height. This is a -90-degree yaw:
    # the head points toward -X and the free handle points toward Arm 1.
    rotate_in_place(goto_pose_arm0, p0, Q0_PICK, Q0_GIVE)

    observed = hammer_position()
    offset = observed - p0
    if not (
        0.035 <= offset[0] <= 0.075
        and abs(offset[1]) <= 0.020
        and abs(offset[2]) <= 0.025
    ):
        raise RuntimeError("Unexpected hammer alignment; retaining Arm 0's grasp.")

    # Translate horizontally above the gap, then lower vertically.
    overhead = p0.copy()
    overhead[:2] += handover_center[:2] - observed[:2]
    p0 = translate(goto_pose_arm0, p0, overhead, Q0_GIVE)

    observed = hammer_position()
    lowered = p0.copy()
    lowered[2] += handover_center[2] - observed[2]
    p0 = translate(goto_pose_arm0, p0, lowered, Q0_GIVE)

    # Correct measured placement before bringing the receiving arm close.
    for _ in range(3):
        observed = hammer_position()
        error = handover_center - observed
        if np.linalg.norm(error) <= 0.003:
            break
        horizontal = p0.copy()
        horizontal[:2] += error[:2]
        p0 = translate(goto_pose_arm0, p0, horizontal, Q0_GIVE)
        vertical = p0.copy()
        vertical[2] += error[2]
        p0 = translate(goto_pose_arm0, p0, vertical, Q0_GIVE)

    observed = hammer_position()
    if (
        np.linalg.norm(observed[:2] - handover_center[:2]) > 0.015
        or not 0.165 <= observed[2] <= 0.185
    ):
        raise RuntimeError("Handover placement is outside tolerance; retaining grasp.")

    receiver = observed + np.array([grasp_offset, 0.0, 0.0])
    if np.linalg.norm(receiver - p0) < 0.09:
        raise RuntimeError("Insufficient gripper separation; retaining grasp.")

    # Arm 1 approaches from above its own end of the handle.
    overhead = receiver.copy()
    overhead[2] = clearance_z
    p1 = translate(goto_pose_arm1, p1, overhead, Q1_TAKE)
    p1 = translate(goto_pose_arm1, p1, receiver, Q1_TAKE)

    if not 0.15 <= hammer_position()[2] <= 0.20:
        raise RuntimeError("Hammer moved outside the handover height; retaining grasp.")

    # Establish the receiving grasp before releasing the donor.
    close_gripper_arm1()
    open_gripper_arm0()

    # Withdraw vertically first, increasing separation throughout.
    retreat = p0.copy()
    retreat[2] = clearance_z
    p0 = translate(goto_pose_arm0, p0, retreat, Q0_GIVE)
    retreat = p0.copy()
    retreat[0] = 0.44
    translate(goto_pose_arm0, p0, retreat, Q0_GIVE)

    # Arm 1 remains closed at the required handover height.
    if not 0.15 <= hammer_position()[2] <= 0.20:
        raise RuntimeError("Final hammer height is outside the success interval.")


main()
