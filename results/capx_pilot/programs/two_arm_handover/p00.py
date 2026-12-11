import numpy as np

# Ignore the unreliable hammer quaternion. The initial handle points toward +Y.
hammer_initial, _ = get_hammer_pose()
hammer_initial = np.asarray(hammer_initial, dtype=float)

q0_initial = np.array([0.0, np.sqrt(0.5), np.sqrt(0.5), 0.0])
q1_down = np.array([0.0, 0.0, 1.0, 0.0])

handover_center = np.array([0.81, 0.0, 0.175])
travel_z = max(0.35, float(hammer_initial[2]) + 0.18)
grasp_offset = 0.05
positions = {}
orientations = {}
motion_functions = {0: goto_pose_arm0, 1: goto_pose_arm1}


def translate(arm, target, step=0.02):
    target = np.asarray(target, dtype=float)
    start = positions[arm].copy()
    count = max(1, int(np.ceil(np.linalg.norm(target - start) / step)))
    for fraction in np.linspace(0.0, 1.0, count + 1)[1:]:
        waypoint = start + fraction * (target - start)
        other = positions.get(1 - arm)
        if other is not None and np.linalg.norm(waypoint - other) < 0.085:
            raise RuntimeError("Motion would violate the gripper clearance.")
        motion_functions[arm](waypoint, orientations[arm])
        positions[arm] = waypoint.copy()


open_gripper_arm0()
open_gripper_arm1()

# Establish elevated poses near the nominal starting positions.
goto_pose_arm1(np.array([1.18, 0.0, travel_z]), q1_down)
positions[1] = np.array([1.18, 0.0, travel_z])
orientations[1] = q1_down.copy()

goto_pose_arm0(np.array([0.44, 0.0, travel_z]), q0_initial)
positions[0] = np.array([0.44, 0.0, travel_z])
orientations[0] = q0_initial.copy()

# Grasp the proximal handle, leaving the distal handle available to Arm 1.
# Both grasp points remain inside even the shortest, 15 cm handle.
pickup = hammer_initial + np.array([0.0, -grasp_offset, 0.0])
translate(0, np.array([pickup[0], pickup[1], travel_z]))
translate(0, pickup)
close_gripper_arm0()

# Lift vertically and verify pickup before crossing the central gap.
translate(0, np.array([pickup[0], pickup[1], travel_z]))
hammer_lifted, _ = get_hammer_pose()
hammer_lifted = np.asarray(hammer_lifted, dtype=float)
if hammer_lifted[2] - hammer_initial[2] < 0.08:
    raise RuntimeError("Hammer pickup was not confirmed; transfer stopped.")

# Rotate at a fixed, elevated grasp position. A -90 degree world-Z rotation
# makes the distal handle point toward +X, toward Arm 1.
for yaw in np.linspace(0.0, -np.pi / 2.0, 13)[1:]:
    angle = np.pi / 4.0 + yaw / 2.0
    quaternion = np.array([0.0, np.cos(angle), np.sin(angle), 0.0])
    goto_pose_arm0(positions[0], quaternion)
    orientations[0] = quaternion

# Use measured handle position to compensate for small grasp offsets.
hammer_rotated, _ = get_hammer_pose()
hammer_rotated = np.asarray(hammer_rotated, dtype=float)
horizontal_target = positions[0].copy()
horizontal_target[:2] += handover_center[:2] - hammer_rotated[:2]
translate(0, horizontal_target)

hammer_above_transfer, _ = get_hammer_pose()
hammer_above_transfer = np.asarray(hammer_above_transfer, dtype=float)
lower_target = positions[0].copy()
lower_target[2] += handover_center[2] - hammer_above_transfer[2]
translate(0, lower_target)

hammer_transfer, _ = get_hammer_pose()
hammer_transfer = np.asarray(hammer_transfer, dtype=float)
if not 0.15 <= hammer_transfer[2] <= 0.20:
    raise RuntimeError("Hammer is outside the required handover height.")

# The grasp centers are approximately 10 cm apart along the handle.
# Arm 1 approaches vertically with its fingers opening across the handle.
receiver_target = hammer_transfer + np.array([grasp_offset, 0.0, 0.0])
if np.linalg.norm(receiver_target[:2] - positions[0][:2]) < 0.085:
    raise RuntimeError("Insufficient clearance for the receiving grasp.")

translate(
    1,
    np.array([receiver_target[0], receiver_target[1], travel_z]),
)
translate(1, receiver_target)
close_gripper_arm1()

# Maintain overlapping support until Arm 1 has closed around the handle.
open_gripper_arm0()

# Withdraw vertically before moving back toward Arm 0's side.
retreat = positions[0].copy()
retreat[2] = max(travel_z, retreat[2] + 0.15)
translate(0, retreat)
translate(0, np.array([0.44, retreat[1], retreat[2]]))
