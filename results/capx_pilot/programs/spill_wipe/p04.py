import numpy as np

position, _, extent = get_object_pose("brown spill", return_bbox_extent=True)
position = np.asarray(position, dtype=float)
if extent is None:
    raise ValueError("Spill extents are required.")
extent = np.asarray(extent, dtype=float)
if (
    position.shape != (3,)
    or extent.shape != (3,)
    or not np.all(np.isfinite(position))
    or not np.all(np.isfinite(extent))
    or np.any(extent < 0)
):
    raise ValueError("Invalid spill position or extents.")

orientation = np.array([0.0, 0.0, 1.0, 0.0])
step = 0.01
x_min, y_min = position[:2] - extent[:2] / 2.0
x_max, y_max = position[:2] + extent[:2] / 2.0

xs = np.linspace(x_min, x_max, int(np.ceil(extent[0] / step)) + 1)
ys = np.linspace(y_min, y_max, int(np.ceil(extent[1] / step)) + 1)

goto_pose(np.array([x_min, y_min, 0.05]), orientation)
for z in np.linspace(0.05, 0.0, 6)[1:]:
    goto_pose(np.array([x_min, y_min, z]), orientation)

last_x, last_y = x_min, y_min
for row, y in enumerate(ys):
    row_xs = xs if row % 2 == 0 else xs[::-1]
    for x in row_xs:
        if x != last_x or y != last_y:
            goto_pose(np.array([x, y, 0.0]), orientation)
            last_x, last_y = x, y

for z in np.linspace(0.0, 0.05, 6)[1:]:
    goto_pose(np.array([last_x, last_y, z]), orientation)
