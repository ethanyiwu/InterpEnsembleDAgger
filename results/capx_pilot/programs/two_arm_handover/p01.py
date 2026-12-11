import numpy as np

# Ignore the unreliable hammer quaternion. Initially the handle points along +Y.
Q0_PICK = np.array([0.0, np.sqrt(0.5), np.sqrt(0.5), 0.0])
Q0_TRANSFER = np.array([0.0, 1.0, 0.0, 0.0])
Q1_TRANSFER = np.array([0.0, 0.0, 1.0, 0.0])

STEP = 0.02
MIN_SEPARATION = 0.08
HANDOVER_Z = 0.175

hammer_initial = np.asarray(get_hammer_pose()[0], dtype=float).copy()
clear_z = max(0.32, hammer_initial[2] + 0.20)
handover = np.array([(0.44 + 1.18) / 2.0, 0.0, HANDOVER_Z])

open_gripper_arm0()
open_gripper_arm1()

# Establish separated staging poses on each arm's own side.
p1 = np.array([1.18, 0.0, clear_z + 0.10])
goto_pose_arm1(p1.copy(), Q1_TRANSFER.copy())

p0 = np.array([0.44, 0.0, clear_z])
goto_pose_arm0(p0.copy(), Q0_PICK.copy())
q0 = Q0_PICK.copy()


def move_arm(arm, destination):
    global p0, p1
    destination = np.asarray(destination, dtype=float)
    start = (p0 if arm == 0 else p1).copy()
    count = max(1, int(np.ceil(np.linalg.norm(destination - start) / STEP)))

    for fraction in np.linspace(0.0, 1.0, count + 1)[1:]:
        waypoint = start + fraction * (destination - start)
        other = p1 if arm == 0 else p0
        if np.linalg.norm(waypoint - other) < MIN_SEPARATION + 0.005:
            raise RuntimeError("Waypoint would violate the gripper clearance.")

        if arm == 0:
            goto_pose_arm0(waypoint.copy(), q0.copy())
            p0 = waypoint.copy()
        else:
            goto_pose_arm1(waypoint.copy(), Q1_TRANSFER.copy())
            p1 = waypoint.copy()


def place_held_hammer(target):
    # Translate only, using measured handle position to correct grasp offsets.
    target = np.asarray(target, dtype=float)
    for _ in range(4):
        measured = np.asarray(get_hammer_pose()[0], dtype=float)
        correction = target - measured
        if np.linalg.norm(correction) < 0.003:
            return
        move_arm(0, p0 + correction)

    measured = np.asarray(get_hammer_pose()[0], dtype=float)
    if np.linalg.norm(target - measured) > 0.008:
        raise RuntimeError("Hammer did not follow Arm 0 reliably.")


# Grasp near the head while leaving the distal handle available for Arm 1.
# The offset remains inside even the shortest, 15 cm handle.
hammer_initial = np.asarray(get_hammer_pose()[0], dtype=float).copy()
pickup = hammer_initial + np.array([0.0, -0.045, 0.0])

move_arm(0, np.array([p0[0], pickup[1], clear_z]))
move_arm(0, np.array([pickup[0], pickup[1], clear_z]))
move_arm(0, pickup)
close_gripper_arm0()

# Lift vertically over the table before rotating or crossing the central gap.
move_arm(0, np.array([p0[0], p0[1], clear_z]))
lifted = np.asarray(get_hammer_pose()[0], dtype=float)
if lifted[2] - hammer_initial[2] < 0.08:
    raise RuntimeError("Pickup failed; do not carry the hammer over the gap.")

# Rotate in place in small increments. A -90 degree world-Z rotation turns
# the handle toward +X: Arm 0 holds its left end and Arm 1 takes its right end.
for yaw in np.linspace(0.0, -np.pi / 2.0, 10)[1:]:
    angle = np.pi / 4.0 + yaw / 2.0
    q0 = np.array([0.0, np.cos(angle), np.sin(angle), 0.0])
    goto_pose_arm0(p0.copy(), q0.copy())

q0 = Q0_TRANSFER.copy()

# Cross at clearance height, then lower vertically at the shared midpoint.
measured = np.asarray(get_hammer_pose()[0], dtype=float)
place_held_hammer(np.array([measured[0], measured[1], clear_z]))
measured = np.asarray(get_hammer_pose()[0], dtype=float)
place_held_hammer(np.array([measured[0], handover[1], clear_z]))
place_held_hammer(np.array([handover[0], handover[1], clear_z]))
place_held_hammer(handover)

measured = np.asarray(get_hammer_pose()[0], dtype=float)
if not 0.15 <= measured[2] <= 0.20:
    raise RuntimeError("Hammer is outside the required handover height.")

# The receiving grasp is on the handle, 5.5 cm toward its free end.
# Nominal gripper separation is 10 cm.
receive = measured + np.array([0.055, 0.0, 0.0])
if np.linalg.norm(receive - p0) < 0.095:
    raise RuntimeError("Insufficient clearance for the receiving grasp.")

# Approach from Arm 1's side above the hammer, then descend vertically.
move_arm(1, np.array([p1[0], receive[1], p1[2]]))
move_arm(1, np.array([receive[0] + 0.18, receive[1], p1[2]]))
move_arm(1, np.array([receive[0], receive[1], p1[2]]))
move_arm(1, receive)
close_gripper_arm1()

# Keep Arm 0 closed until Arm 1 has completed its grasp.
measured = np.asarray(get_hammer_pose()[0], dtype=float)
if not 0.15 <= measured[2] <= 0.20:
    raise RuntimeError("Handover height changed; retain both grasps.")

open_gripper_arm0()

# Withdraw vertically before retreating toward Arm 0's base.
move_arm(0, np.array([p0[0], p0[1], max(clear_z, p0[2] + 0.16)]))
move_arm(0, np.array([0.44, p0[1], p0[2]]))

# Arm 1 remains closed, holding the handle at the handover height.
