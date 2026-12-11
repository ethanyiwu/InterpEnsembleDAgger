import numpy as np

position, _, extent = get_object_pose("brown spill", return_bbox_extent=True)
position = np.asarray(position, dtype=float)
extent = np.asarray(extent, dtype=float)

if position.shape != (3,) or extent.shape != (3,):
    raise ValueError("Expected three-dimensional spill position and extents.")
if not np.all(np.isfinite(position)) or not np.all(np.isfinite(extent)):
    raise ValueError("Spill position and extents must be finite.")
if np.any(extent < 0):
    raise ValueError("Spill extents must be nonnegative.")

orientation = np.array([0.0, 0.0, 1.0, 0.0])
x_min, y_min = position[:2] - extent[:2] / 2.0
x_max, y_max = position[:2] + extent[:2] / 2.0

max_step = 0.01
row_spacing = 0.005
current = np.array([x_min, y_min, 0.05])
goto_pose(current.copy(), orientation.copy())

def move_in_small_steps(target):
    global current
    target = np.asarray(target, dtype=float)
    start = current.copy()
    distance = np.linalg.norm(target - start)
    if distance == 0.0:
        return
    steps = max(1, int(np.ceil(distance / max_step)))
    for i in range(1, steps + 1):
        waypoint = start + (target - start) * (i / steps)
        goto_pose(waypoint, orientation.copy())
    current = target.copy()

move_in_small_steps([x_min, y_min, 0.0])

row_count = max(1, int(np.ceil((y_max - y_min) / row_spacing)))
for row, y in enumerate(np.linspace(y_min, y_max, row_count + 1)):
    move_in_small_steps([current[0], y, 0.0])
    target_x = x_max if row % 2 == 0 else x_min
    move_in_small_steps([target_x, y, 0.0])

move_in_small_steps([current[0], current[1], 0.05])
