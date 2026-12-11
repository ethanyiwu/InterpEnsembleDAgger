import numpy as np

Q0_PICK = np.array([0.0, 1.0, 1.0, 0.0]) / np.sqrt(2.0)
Q0_HANDOVER = np.array([0.0, 1.0, 0.0, 0.0])
Q1 = np.array([0.0, 0.0, 1.0, 0.0])

# Both grasp locations remain on a handle as short as 0.15 m.
DONOR_OFFSET = -0.045
RECEIVER_OFFSET = 0.055
TARGET_Z = 0.175
MIN_SEPARATION = 0.08

hammer_initial, _ = get_hammer_pose()
hammer_initial = np.asarray(hammer_initial, dtype=float).copy()
safe_z = max(0.35, hammer_initial[2] + 0.22)

positions = [
    np.array([0.44, 0.0, safe_z]),
    np.array([1.18, 0.0, safe_z]),
]
orientations = [Q0_PICK.copy(), Q1.copy()]
goto = [goto_pose_arm0, goto_pose_arm1]


def translate(arm, target, step=0.02):
    target = np.asarray(target, dtype=float)
    start = positions[arm].copy()
    count = max(1, int(np.ceil(np.linalg.norm(target - start) / step)))
    for i in range(1, count + 1):
        waypoint = start + (target - start) * (i / count)
        if np.linalg.norm(waypoint - positions[1 - arm]) < MIN_SEPARATION:
            raise RuntimeError("Motion would violate the gripper clearance.")
        goto[arm](waypoint.copy(), orientations[arm].copy())
        positions[arm] = waypoint.copy()


def hammer_position():
    position, _ = get_hammer_pose()
    return np.asarray(position, dtype=float).copy()


# Establish separated, elevated staging poses before approaching the table.
open_gripper_arm1()
goto_pose_arm1(positions[1].copy(), Q1.copy())
open_gripper_arm0()
goto_pose_arm0(positions[0].copy(), Q0_PICK.copy())

grasp = hammer_initial + np.array([0.0, DONOR_OFFSET, 0.0])
above_grasp = grasp.copy()
above_grasp[2] = safe_z
translate(0, above_grasp)
translate(0, grasp, step=0.01)
close_gripper_arm0()

# Check that the hammer follows a short lift while still above its table.
before_lift = hammer_position()
lift = positions[0].copy()
lift[2] += 0.05
translate(0, lift, step=0.01)
after_lift = hammer_position()
if np.linalg.norm((after_lift - before_lift) - np.array([0.0, 0.0, 0.05])) > 0.02:
    raise RuntimeError("Hammer pickup was not confirmed; transfer stopped.")

lift[2] = safe_z
translate(0, lift)

# Rotate in place on Arm 0's side, with the hammer clear of the table.
# A -90-degree world-Z rotation turns the handle from +Y toward +X.
# The donor then holds the left portion; the receiver takes the right portion.
rotation_position = positions[0].copy()
for yaw in np.linspace(0.0, -np.pi / 2.0, 19)[1:]:
    c, s = np.cos(yaw / 2.0), np.sin(yaw / 2.0)
    quaternion = np.array([
        0.0,
        (c - s) / np.sqrt(2.0),
        (c + s) / np.sqrt(2.0),
        0.0,
    ])
    goto_pose_arm0(rotation_position.copy(), quaternion)
    orientations[0] = quaternion.copy()
orientations[0] = Q0_HANDOVER.copy()

# Position the two grasp points symmetrically around the initial-arm midpoint.
midpoint_x = (0.44 + 1.18) / 2.0
target_center = np.array([
    midpoint_x - (DONOR_OFFSET + RECEIVER_OFFSET) / 2.0,
    0.0,
    TARGET_Z,
])

# Translate above the gap first; lower only after reaching the handover location.
observed = hammer_position()
overhead = positions[0].copy()
overhead[:2] += target_center[:2] - observed[:2]
translate(0, overhead)

observed = hammer_position()
lowered = positions[0] + np.array([0.0, 0.0, TARGET_Z - observed[2]])
translate(0, lowered, step=0.01)

# Correct small placement errors using the reliable handle-center position.
for _ in range(3):
    observed = hammer_position()
    error = target_center - observed
    if np.linalg.norm(error) < 0.003:
        break
    if np.linalg.norm(error) > 0.03:
        raise RuntimeError("Hammer moved unexpectedly; donor remains closed.")
    translate(0, positions[0] + error, step=0.005)

observed = hammer_position()
if not 0.15 <= observed[2] <= 0.20:
    raise RuntimeError("Hammer is outside the required handover height.")

receiver_grasp = observed + np.array([RECEIVER_OFFSET, 0.0, 0.0])
if np.linalg.norm(receiver_grasp - positions[0]) < 0.09:
    raise RuntimeError("Insufficient clearance for the receiving gripper.")

# Approach vertically with the jaws opening across the X-aligned handle.
receiver_above = receiver_grasp.copy()
receiver_above[2] = max(safe_z, receiver_grasp[2] + 0.15)
translate(1, receiver_above)
translate(1, receiver_grasp, step=0.01)
close_gripper_arm1()

# Establish the receiving grasp before releasing the donor.
open_gripper_arm0()
donor_retreat = positions[0].copy()
donor_retreat[2] += 0.15
translate(0, donor_retreat, step=0.01)
donor_retreat[0] = 0.44
translate(0, donor_retreat)

# Leave Arm 1 closed and the hammer at the successful handover height.
final_position = hammer_position()
if not 0.15 <= final_position[2] <= 0.20:
    raise RuntimeError("The hammer did not remain at the required handover height.")
