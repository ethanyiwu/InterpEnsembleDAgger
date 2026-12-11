import numpy as np

position, _, extent = get_object_pose("brown spill", return_bbox_extent=True)
position = np.asarray(position, dtype=float)
extent = np.asarray(extent, dtype=float)

if position.shape != (3,) or extent.shape != (3,):
    raise ValueError("Expected a 3D spill position and bounding-box extent.")
if not np.all(np.isfinite(position)) or not np.all(np.isfinite(extent)):
    raise ValueError("Spill position and extent must be finite.")
if np.any(extent < 0):
    raise ValueError("Spill extents must be nonnegative.")

orientation = np.array([0.0, 0.0, 1.0, 0.0])
x_min, y_min = position[:2] - extent[:2] / 2.0
x_max, y_max = position[:2] + extent[:2] / 2.0

max_step = 0.01
xs = np.linspace(x_min, x_max, max(2, int(np.ceil((x_max - x_min) / max_step)) + 1))
ys = np.linspace(y_min, y_max, max(2, int(np.ceil((y_max - y_min) / max_step)) + 1))

goto_pose(np.array([x_min, y_min, 0.05]), orientation)
for z in np.linspace(0.04, 0.0, 5):
    goto_pose(np.array([x_min, y_min, z]), orientation)

last_x, last_y = x_min, y_min
for row, y in enumerate(ys):
    row_xs = xs if row % 2 == 0 else xs[::-1]
    for x in row_xs:
        if x != last_x or y != last_y:
            goto_pose(np.array([x, y, 0.0]), orientation)
        last_x, last_y = x, y

for z in np.linspace(0.01, 0.05, 5):
    goto_pose(np.array([last_x, last_y, z]), orientation)
