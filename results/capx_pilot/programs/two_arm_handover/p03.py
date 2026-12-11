import numpy as np

Q0_PICK = np.array([0.0, np.sqrt(0.5), np.sqrt(0.5), 0.0])
Q1 = np.array([0.0, 0.0, 1.0, 0.0])
HANDOVER = np.array([0.81, 0.0, 0.175])
MIN_BUFFER = 0.085


def hammer_position():
    position, _ = get_hammer_pose()
    position = np.asarray(position, dtype=float).copy()
    if position.shape != (3,) or not np.all(np.isfinite(position)):
        raise RuntimeError("Invalid hammer position.")
    return position


initial_hammer = hammer_position()
safe_z = max(0.40, initial_hammer[2] + 0.25)

positions = [
    np.array([0.44, 0.0, safe_z]),
    np.array([1.18, 0.0, safe_z]),
]
orientations = [Q0_PICK.copy(), Q1.copy()]
goto = [goto_pose_arm0, goto_pose_arm1]


def translate(arm, target, step=0.02):
    target = np.asarray(target, dtype=float)
    start = positions[arm].copy()
    displacement = target - start
    other = positions[1 - arm]

    # Check the whole translation segment against the stationary gripper.
    length_squared = float(np.dot(displacement, displacement))
    fraction = (
        np.clip(np.dot(other - start, displacement) / length_squared, 0.0, 1.0)
        if length_squared > 0.0
        else 0.0
    )
    closest = start + fraction * displacement
    if np.linalg.norm(closest - other) < MIN_BUFFER:
        raise RuntimeError("Requested motion violates the gripper clearance.")

    count = max(1, int(np.ceil(np.linalg.norm(displacement) / step)))
    for index in range(1, count + 1):
        waypoint = start + displacement * (index / count)
        goto[arm](waypoint.copy(), orientations[arm].copy())
        positions[arm] = waypoint.copy()


open_gripper_arm1()
goto_pose_arm1(positions[1].copy(), orientations[1].copy())
open_gripper_arm0()
goto_pose_arm0(positions[0].copy(), orientations[0].copy())

# Grasp near the head end of the handle, leaving its opposite end exposed.
acquired = False
for handle_offset in (-0.050, -0.040, -0.055):
    before = hammer_position()
    grasp = before + np.array([0.0, handle_offset, 0.0])

    translate(0, np.array([positions[0][0], positions[0][1], safe_z]))
    translate(0, np.array([grasp[0], grasp[1], safe_z]))
    translate(0, grasp + np.array([0.0, 0.0, 0.08]))
    translate(0, grasp, step=0.01)
    close_gripper_arm0()

    translate(0, grasp + np.array([0.0, 0.0, 0.08]), step=0.01)
    after = hammer_position()
    if after[2] - before[2] > 0.045:
        acquired = True
        break

    # Failed attempts remain above the original supporting table.
    open_gripper_arm0()

if not acquired:
    raise RuntimeError("Hammer pickup failed; transfer across the gap cancelled.")

translate(0, np.array([positions[0][0], positions[0][1], safe_z]))

# Rotate at fixed TCP while still over the pickup side.
# A -90-degree yaw points the handle toward Arm 1 along +X.
for yaw in np.linspace(0.0, -np.pi / 2.0, 19)[1:]:
    angle = np.pi / 4.0 + yaw / 2.0
    orientations[0] = np.array([0.0, np.cos(angle), np.sin(angle), 0.0])
    goto_pose_arm0(positions[0].copy(), orientations[0].copy())

# Use the measured handle midpoint to account for the off-center grasp.
measured = hammer_position()
transfer_grasp = positions[0] + HANDOVER - measured

# Cross the gap at clearance height, then lower vertically.
translate(0, np.array([transfer_grasp[0], transfer_grasp[1], safe_z]))
translate(0, transfer_grasp, step=0.01)

# Correct any small placement error while Arm 0 still holds the hammer.
for _ in range(3):
    measured = hammer_position()
    correction = HANDOVER - measured
    if np.linalg.norm(correction) <= 0.003:
        break
    translate(0, positions[0] + correction, step=0.005)

measured = hammer_position()
if not 0.15 <= measured[2] <= 0.20:
    raise RuntimeError("Hammer is outside the required handover height.")

# +55 mm is on the handle even for the shortest, 150 mm handle.
receiver_grasp = measured + np.array([0.055, 0.0, 0.0])
if np.linalg.norm(receiver_grasp[:2] - positions[0][:2]) < 0.095:
    raise RuntimeError("Insufficient clearance between the two grasp locations.")

# Arm 1 approaches vertically from its own side with jaws opening along Y.
translate(1, np.array([receiver_grasp[0], receiver_grasp[1], safe_z]))
translate(1, receiver_grasp + np.array([0.0, 0.0, 0.10]))
translate(1, receiver_grasp, step=0.005)
close_gripper_arm1()

# Keep Arm 0 closed until Arm 1 has completed its grasp.
open_gripper_arm0()
translate(0, positions[0] + np.array([0.0, 0.0, 0.16]), step=0.01)

final_hammer = hammer_position()
if not 0.15 <= final_hammer[2] <= 0.20:
    raise RuntimeError("Hammer did not remain at the required handover height.")
