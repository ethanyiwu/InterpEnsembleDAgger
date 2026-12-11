import math
import time
import numpy as np

# The handle initially points along +Y. Grasp its headward section with
# Arm 0, then rotate it toward +X so Arm 1 can grasp the opposite section.
# Both grasp points remain inside even the shortest (0.15 m) handle.
GRASP_OFFSET = 0.055
MIN_SEPARATION = 0.08
HANDOVER_CENTER = np.array([0.81, 0.0, 0.175])
STEP = 0.02

def unit(q):
    q = np.asarray(q, dtype=float)
    return q / np.linalg.norm(q)

Q0_PICK = unit([0.0, 0.707, 0.707, 0.0])
Q1_RECEIVE = unit([0.0, 0.0, 1.0, 0.0])

def hammer_position():
    position, _ = get_hammer_pose()
    position = np.asarray(position, dtype=float).copy()
    if position.shape != (3,) or not np.all(np.isfinite(position)):
        raise RuntimeError("Invalid hammer position; stopping.")
    return position

def quaternion_multiply(a, b):
    aw, ax, ay, az = a
    bw, bx, by, bz = b
    return unit([
        aw * bw - ax * bx - ay * by - az * bz,
        aw * bx + ax * bw + ay * bz - az * by,
        aw * by - ax * bz + ay * bw + az * bx,
        aw * bz + ax * by - ay * bx + az * bw,
    ])

positions = {}
orientations = {}
go = {0: goto_pose_arm0, 1: goto_pose_arm1}

def check_separation(arm, position):
    other = 1 - arm
    if other in positions:
        distance = np.linalg.norm(position - positions[other])
        if distance < MIN_SEPARATION + 0.005:
            raise RuntimeError("Requested motion violates gripper clearance.")

def translate(arm, target):
    target = np.asarray(target, dtype=float)
    start = positions[arm].copy()
    count = max(1, int(math.ceil(np.linalg.norm(target - start) / STEP)))
    for i in range(1, count + 1):
        waypoint = start + (target - start) * (i / count)
        check_separation(arm, waypoint)
        go[arm](waypoint.copy(), orientations[arm].copy())
        positions[arm] = waypoint.copy()

def change_height(arm, height):
    target = positions[arm].copy()
    target[2] = height
    translate(arm, target)

initial_hammer = hammer_position()
travel_height = max(0.40, float(initial_hammer[2]) + 0.22)
parking_height = travel_height + 0.10

# No end-effector pose getter is provided. Bootstrap above the supplied
# approximate starting XY positions; subsequent motions use short steps.
open_gripper_arm1()
p1 = np.array([1.18, 0.0, parking_height])
goto_pose_arm1(p1.copy(), Q1_RECEIVE.copy())
positions[1] = p1
orientations[1] = Q1_RECEIVE.copy()

open_gripper_arm0()
p0 = np.array([0.44, 0.0, travel_height])
check_separation(0, p0)
goto_pose_arm0(p0.copy(), Q0_PICK.copy())
positions[0] = p0
orientations[0] = Q0_PICK.copy()

# Approach vertically with the fingers opening across the handle.
initial_hammer = hammer_position()
pickup = initial_hammer + np.array([0.0, -GRASP_OFFSET, 0.0])
hover = pickup.copy()
hover[2] = travel_height
translate(0, hover)
translate(0, pickup)
close_gripper_arm0()
time.sleep(0.25)

# Verify the pickup while still directly over the supporting table.
change_height(0, pickup[2] + 0.04)
lifted_hammer = hammer_position()
if lifted_hammer[2] - initial_hammer[2] < 0.02:
    change_height(0, pickup[2])
    open_gripper_arm0()
    change_height(0, travel_height)
    raise RuntimeError("Hammer did not follow Arm 0; transfer stopped over the table.")

change_height(0, travel_height)

# Rotate in place, above the table, before translating toward the gap.
# A -90 degree world-Z rotation maps handle +Y to +X and leaves its
# head on Arm 0's side. The gripper opening then lies along Y.
for angle in np.linspace(0.0, -math.pi / 2.0, 19)[1:]:
    yaw = np.array([math.cos(angle / 2.0), 0.0, 0.0,
                    math.sin(angle / 2.0)])
    q = quaternion_multiply(yaw, Q0_PICK)
    goto_pose_arm0(positions[0].copy(), q.copy())
    orientations[0] = q

# Carry the hammer horizontally at clearance height, then lower it.
observed = hammer_position()
target = positions[0].copy()
target[:2] += HANDOVER_CENTER[:2] - observed[:2]
translate(0, target)

observed = hammer_position()
change_height(0, positions[0][2] + HANDOVER_CENTER[2] - observed[2])

# Correct residual placement using the handle-center position only;
# its reported quaternion is deliberately unused.
for _ in range(3):
    observed = hammer_position()
    error = HANDOVER_CENTER - observed
    if np.linalg.norm(error) < 0.003:
        break
    target = positions[0].copy()
    target[:2] += error[:2]
    translate(0, target)
    change_height(0, positions[0][2] + error[2])

observed = hammer_position()
if not 0.16 <= observed[2] <= 0.19:
    raise RuntimeError("Handover height is incorrect; Arm 0 retains the hammer.")

# Arm 1 grasps the handle's +X section, approximately 11 cm from Arm 0.
receiver = observed + np.array([GRASP_OFFSET, 0.0, 0.0])
if np.linalg.norm(receiver[:2] - positions[0][:2]) < 0.10:
    raise RuntimeError("Insufficient transfer clearance; Arm 0 retains the hammer.")

receiver_hover = receiver.copy()
receiver_hover[2] = parking_height
translate(1, receiver_hover)
translate(1, receiver)
close_gripper_arm1()
time.sleep(0.30)

observed = hammer_position()
if not 0.15 <= observed[2] <= 0.20:
    raise RuntimeError("Hammer moved outside the handover height; retaining both grasps.")

# Establish Arm 1's grasp before releasing over the unrecoverable gap.
open_gripper_arm0()
change_height(0, max(travel_height, positions[0][2] + 0.18))

retreat = positions[0].copy()
retreat[0] = 0.44
translate(0, retreat)

time.sleep(0.25)
final_hammer = hammer_position()
if (
    not 0.15 <= final_hammer[2] <= 0.20
    or np.linalg.norm(final_hammer[:2] - HANDOVER_CENTER[:2]) > 0.035
):
    raise RuntimeError("Hammer retention by Arm 1 could not be verified.")
