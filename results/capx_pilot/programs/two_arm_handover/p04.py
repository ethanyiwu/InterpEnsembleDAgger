import math
import numpy as np

# Grip opposite portions of the handle, 10 cm apart. Rotating the
# handle from +Y to +X lets the arms approach from opposite sides.
GRIP_OFFSET = 0.05
MIN_SEPARATION = 0.08
HANDOVER_CENTER = np.array([0.81, 0.0, 0.175])
STEP = 0.02

q0_pick = np.array([0.0, 1.0, 1.0, 0.0])
q0_pick /= np.linalg.norm(q0_pick)
q1 = np.array([0.0, 0.0, 1.0, 0.0])

hammer_initial = np.asarray(get_hammer_pose()[0], dtype=float).copy()
clear_z = max(0.35, hammer_initial[2] + 0.20)

positions = [None, None]
orientations = [q0_pick.copy(), q1.copy()]
goto = [goto_pose_arm0, goto_pose_arm1]


def move(arm, target):
    """Translate with fixed orientation, checking gripper clearance."""
    target = np.asarray(target, dtype=float)
    start = positions[arm]
    other = positions[1 - arm]

    if start is not None and other is not None:
        segment = target - start
        length_squared = float(np.dot(segment, segment))
        fraction = (
            np.clip(np.dot(other - start, segment) / length_squared, 0.0, 1.0)
            if length_squared > 0.0 else 0.0
        )
        nearest = start + fraction * segment
        if np.linalg.norm(nearest - other) < MIN_SEPARATION:
            raise RuntimeError("Planned movement violates gripper clearance.")

    if start is None:
        goto[arm](target.copy(), orientations[arm].copy())
    else:
        count = max(1, int(math.ceil(np.linalg.norm(target - start) / STEP)))
        for fraction in np.linspace(0.0, 1.0, count + 1)[1:]:
            waypoint = start + fraction * (target - start)
            goto[arm](waypoint.copy(), orientations[arm].copy())

    positions[arm] = target.copy()


# Establish separated staging poses before approaching the hammer.
open_gripper_arm1()
move(1, [1.18, 0.0, clear_z])
open_gripper_arm0()
move(0, [0.44, 0.0, clear_z])

# The pose reports the handle midpoint; grasp 5 cm toward the head,
# remaining on the handle even for its shortest possible length.
pickup = hammer_initial + np.array([0.0, -GRIP_OFFSET, 0.0])
move(0, [positions[0][0], pickup[1], clear_z])
move(0, [pickup[0], pickup[1], clear_z])
move(0, pickup)
close_gripper_arm0()

# Lift vertically and verify pickup before entering the central gap.
move(0, [pickup[0], pickup[1], clear_z])
lifted_center = np.asarray(get_hammer_pose()[0], dtype=float)
expected_center = hammer_initial + np.array(
    [0.0, 0.0, clear_z - pickup[2]]
)
if np.linalg.norm(lifted_center - expected_center) > 0.035:
    raise RuntimeError("Hammer pickup was not confirmed; transfer stopped.")

# Rotate in place above the pickup area. A -90 degree world-Z
# rotation maps the handle's +Y direction to +X.
for angle in np.linspace(0.0, -math.pi / 2.0, 13)[1:]:
    c = math.cos(angle / 2.0)
    s = math.sin(angle / 2.0)
    a = 1.0 / math.sqrt(2.0)
    orientations[0] = np.array([0.0, a * (c - s), a * (c + s), 0.0])
    goto_pose_arm0(positions[0].copy(), orientations[0].copy())

rotated_center = np.asarray(get_hammer_pose()[0], dtype=float)
handle_offset = rotated_center - positions[0]
if np.linalg.norm(handle_offset - np.array([GRIP_OFFSET, 0.0, 0.0])) > 0.035:
    raise RuntimeError("Hammer alignment was not confirmed; transfer stopped.")

# Use measured grasp offset to place the hammer midpoint at z=0.175.
holder_target = HANDOVER_CENTER - handle_offset
move(0, [positions[0][0], holder_target[1], clear_z])
move(0, [holder_target[0], holder_target[1], clear_z])
move(0, holder_target)

center = np.asarray(get_hammer_pose()[0], dtype=float)
if np.linalg.norm(center - HANDOVER_CENTER) > 0.01:
    move(0, positions[0] + HANDOVER_CENTER - center)

center = np.asarray(get_hammer_pose()[0], dtype=float)
if not 0.15 <= center[2] <= 0.20:
    raise RuntimeError("Hammer is outside the required handover height.")

receiver_target = center + np.array([GRIP_OFFSET, 0.0, 0.0])
if receiver_target[0] - positions[0][0] < 0.09:
    raise RuntimeError("Insufficient space between the two handle grasps.")

# Approach vertically at the opposite handle segment. Both grippers
# open along Y, perpendicular to the now X-aligned handle.
move(1, [positions[1][0], receiver_target[1], clear_z])
move(1, [receiver_target[0], receiver_target[1], clear_z])
move(1, receiver_target)
close_gripper_arm1()

# Keep Arm 0 closed until Arm 1 has completed its grasp.
open_gripper_arm0()
move(0, [positions[0][0], positions[0][1], clear_z])
move(0, [0.44, positions[0][1], clear_z])

# Arm 1 holds the handle at the required handover height.
final_center = np.asarray(get_hammer_pose()[0], dtype=float)
if not 0.15 <= final_center[2] <= 0.20:
    raise RuntimeError("Hammer did not remain at the required handover height.")
