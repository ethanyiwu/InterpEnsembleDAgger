import numpy as np

# Grasp near the head, leaving the +Y end of even a 15 cm handle free.
# Rotate the handle toward +X so the receiving arm approaches from its side.
hammer_initial = np.asarray(get_hammer_pose()[0], dtype=float).copy()
handover_center = np.array([(0.44 + 1.18) / 2.0, 0.0, 0.175])
safe_z = max(0.40, float(hammer_initial[2]) + 0.25)

q_pick = np.array([0.0, np.sqrt(0.5), np.sqrt(0.5), 0.0])
q_give = np.array([0.0, 1.0, 0.0, 0.0])
q_receive = np.array([0.0, 0.0, 1.0, 0.0])

positions = {}
orientations = {}
go = (goto_pose_arm0, goto_pose_arm1)


def check_clearance(arm, start, end):
    other = positions.get(1 - arm)
    if other is None:
        return
    segment = end - start
    length_squared = float(segment @ segment)
    t = (
        np.clip(float((other - start) @ segment) / length_squared, 0.0, 1.0)
        if length_squared > 0.0 else 0.0
    )
    if np.linalg.norm(start + t * segment - other) < 0.09:
        raise RuntimeError("Motion would violate the gripper clearance buffer.")


def translate(arm, target, step=0.02):
    target = np.asarray(target, dtype=float)
    start = positions[arm].copy()
    check_clearance(arm, start, target)
    count = max(1, int(np.ceil(np.linalg.norm(target - start) / step)))
    for fraction in np.linspace(0.0, 1.0, count + 1)[1:]:
        waypoint = start + fraction * (target - start)
        go[arm](waypoint, orientations[arm])
        positions[arm] = waypoint.copy()


# Establish separated overhead staging poses before approaching the hammer.
open_gripper_arm1()
positions[1] = np.array([1.18, 0.0, safe_z + 0.12])
orientations[1] = q_receive.copy()
goto_pose_arm1(positions[1], orientations[1])

open_gripper_arm0()
positions[0] = np.array([0.44, 0.0, safe_z])
orientations[0] = q_pick.copy()
goto_pose_arm0(positions[0], orientations[0])

grasp0 = hammer_initial + np.array([0.0, -0.05, 0.0])
translate(0, np.array([grasp0[0], grasp0[1], safe_z]))
translate(0, grasp0, step=0.01)
close_gripper_arm0()

# Verify that the hammer follows the first lift while still above its table.
before_lift = np.asarray(get_hammer_pose()[0], dtype=float).copy()
translate(0, positions[0] + np.array([0.0, 0.0, 0.10]), step=0.01)
after_lift = np.asarray(get_hammer_pose()[0], dtype=float).copy()
if after_lift[2] - before_lift[2] < 0.06:
    raise RuntimeError("Pickup was not verified; stopping before crossing the gap.")

translate(0, np.array([positions[0][0], positions[0][1], safe_z]))

# Rotate in place above the table, separately from all translation.
# A -90 degree world-Z rotation maps the handle's +Y direction to +X.
for yaw in np.linspace(0.0, -np.pi / 2.0, 13)[1:]:
    half_angle = np.pi / 4.0 + yaw / 2.0
    orientations[0] = np.array([
        0.0, np.cos(half_angle), np.sin(half_angle), 0.0
    ])
    goto_pose_arm0(positions[0], orientations[0])
orientations[0] = q_give.copy()

# Carry horizontally at clearance height before lowering over the midpoint.
hammer_now = np.asarray(get_hammer_pose()[0], dtype=float)
shift = handover_center - hammer_now
shift[2] = 0.0
translate(0, positions[0] + shift)

hammer_now = np.asarray(get_hammer_pose()[0], dtype=float)
translate(
    0,
    positions[0] + np.array([0.0, 0.0, 0.175 - hammer_now[2]]),
    step=0.01,
)

# Correct using the measured handle center; do not rely on its quaternion.
for _ in range(3):
    hammer_now = np.asarray(get_hammer_pose()[0], dtype=float)
    error = handover_center - hammer_now
    if np.linalg.norm(error) < 0.003:
        break
    translate(0, positions[0] + error, step=0.01)

hammer_now = np.asarray(get_hammer_pose()[0], dtype=float).copy()
if not 0.155 <= hammer_now[2] <= 0.195:
    raise RuntimeError("Hammer is outside the handover height range.")

# The two grasps are approximately 10.5 cm apart on the handle.
# Approach vertically so the receiving gripper never passes the giving gripper.
grasp1 = hammer_now + np.array([0.055, 0.0, 0.0])
if np.linalg.norm(grasp1[:2] - positions[0][:2]) < 0.095:
    raise RuntimeError("Insufficient separation between the two handle grasps.")

translate(1, np.array([grasp1[0], grasp1[1], safe_z + 0.12]))
translate(1, grasp1, step=0.01)
close_gripper_arm1()

hammer_now = np.asarray(get_hammer_pose()[0], dtype=float)
if not 0.15 <= hammer_now[2] <= 0.20:
    raise RuntimeError("Handover height changed; retaining Arm 0's grasp.")

# Release only after Arm 1 closes. Withdraw upward before moving sideways,
# leaving Arm 1 holding the handle at the required hammer height.
open_gripper_arm0()
translate(0, positions[0] + np.array([0.0, 0.0, 0.16]), step=0.01)
translate(0, positions[0] + np.array([-0.15, 0.0, 0.0]))
