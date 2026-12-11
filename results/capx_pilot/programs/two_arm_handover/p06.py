import numpy as np

# Grasp opposite portions of even the shortest (15 cm) handle.
# Rotate the handle toward Arm 1 so the wrists remain on opposite sides.
HANDLE_OFFSET = 0.05
MIN_SEPARATION = 0.08
HANDOVER_Z = 0.175
STEP = 0.025

q0_pick = np.array([0.0, 1.0, 1.0, 0.0]) / np.sqrt(2.0)
q0_transfer = np.array([0.0, 1.0, 0.0, 0.0])
q1 = np.array([0.0, 0.0, 1.0, 0.0])

hammer_initial, _ = get_hammer_pose()
hammer_initial = np.asarray(hammer_initial, dtype=float).copy()

initial_xy0 = np.array([0.44, 0.0])
initial_xy1 = np.array([1.18, 0.0])
handover_xy = (initial_xy0 + initial_xy1) / 2.0
carry_z = max(float(hammer_initial[2]) + 0.22, 0.35)
park_z = carry_z + 0.12

positions = {}
orientations = {}
commands = {0: goto_pose_arm0, 1: goto_pose_arm1}


def move(arm, target):
    """Translate in short increments without changing orientation."""
    target = np.asarray(target, dtype=float)
    start = positions[arm].copy()
    count = max(1, int(np.ceil(np.linalg.norm(target - start) / STEP)))
    for fraction in np.linspace(0.0, 1.0, count + 1)[1:]:
        waypoint = start + fraction * (target - start)
        other = 1 - arm
        if other in positions:
            if np.linalg.norm(waypoint - positions[other]) < MIN_SEPARATION:
                raise RuntimeError("Motion would violate gripper clearance.")
        commands[arm](waypoint.copy(), orientations[arm].copy())
        positions[arm] = waypoint.copy()


# Establish elevated poses above the approximate initial gripper locations.
# Their wide horizontal separation keeps these initial motions independent.
open_gripper_arm1()
positions[1] = np.array([*initial_xy1, park_z])
orientations[1] = q1.copy()
goto_pose_arm1(positions[1].copy(), q1.copy())

open_gripper_arm0()
positions[0] = np.array([*initial_xy0, carry_z])
orientations[0] = q0_pick.copy()
goto_pose_arm0(positions[0].copy(), q0_pick.copy())

# Arm 0 grasps the headward portion of the handle, leaving its tip available.
pick = hammer_initial + np.array([0.0, -HANDLE_OFFSET, 0.0])
move(0, np.array([pick[0], pick[1], carry_z]))
move(0, pick)
close_gripper_arm0()

move(0, pick + np.array([0.0, 0.0, 0.10]))
hammer_lifted, _ = get_hammer_pose()
hammer_lifted = np.asarray(hammer_lifted, dtype=float)
if hammer_lifted[2] - hammer_initial[2] < 0.06:
    # Remain above the original table region if the pickup failed.
    raise RuntimeError("Hammer pickup could not be verified.")

move(0, np.array([pick[0], pick[1], carry_z]))

# Rotate in place at clearance height: handle +Y becomes handle +X.
for yaw in np.linspace(0.0, -np.pi / 2.0, 7)[1:]:
    angle = np.pi / 4.0 + yaw / 2.0
    quaternion = np.array([0.0, np.cos(angle), np.sin(angle), 0.0])
    goto_pose_arm0(positions[0].copy(), quaternion)
    orientations[0] = quaternion.copy()
orientations[0] = q0_transfer.copy()

# Measure the actual held offset instead of trusting the hammer quaternion.
hammer_rotated, _ = get_hammer_pose()
held_offset = np.asarray(hammer_rotated, dtype=float) - positions[0]
if held_offset[0] < 0.035 or abs(held_offset[1]) > 0.025:
    raise RuntimeError("The expected handle orientation was not achieved.")

# Translate above the midpoint before descending into the handover region.
desired_center = np.array([*handover_xy, HANDOVER_Z])
transfer_grip = desired_center - held_offset
move(0, np.array([transfer_grip[0], transfer_grip[1], carry_z]))
move(0, transfer_grip)

# Correct small placement errors while Arm 0 retains ownership.
for _ in range(3):
    center, _ = get_hammer_pose()
    center = np.asarray(center, dtype=float)
    error = desired_center - center
    if np.linalg.norm(error) <= 0.003:
        break
    move(0, positions[0] + error)

center, _ = get_hammer_pose()
center = np.asarray(center, dtype=float)
if not 0.15 <= center[2] <= 0.20:
    raise RuntimeError("Hammer is outside the required handover height.")

receive = center + np.array([HANDLE_OFFSET, 0.0, 0.0])
if np.linalg.norm(receive - positions[0]) < 0.095:
    raise RuntimeError("Insufficient clearance between the two grasps.")

# Descend beyond the handle tip, then approach horizontally from +X.
# Arm 1's fingers open along Y and straddle the handle.
staging = receive + np.array([0.16, 0.0, 0.0])
move(1, np.array([staging[0], staging[1], park_z]))
move(1, staging)
move(1, receive)
close_gripper_arm1()

# Transfer ownership before withdrawing Arm 0 vertically.
open_gripper_arm0()
move(0, positions[0] + np.array([0.0, 0.0, 0.14]))
move(0, positions[0] + np.array([-0.15, 0.0, 0.0]))

final_center, _ = get_hammer_pose()
final_center = np.asarray(final_center, dtype=float)
if (
    not 0.15 <= final_center[2] <= 0.20
    or np.linalg.norm(final_center[:2] - center[:2]) > 0.025
):
    raise RuntimeError("The final handover pose could not be verified.")
