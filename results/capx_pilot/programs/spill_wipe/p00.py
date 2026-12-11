import numpy as np

position, _, extent = get_object_pose("brown spill", return_bbox_extent=True)
position = np.asarray(position, dtype=float)
extent = np.asarray(extent, dtype=float)

if position.shape != (3,) or extent.shape != (3,):
    raise ValueError("The spill position and full bounding-box extents are required.")
if not np.all(np.isfinite(position)) or not np.all(np.isfinite(extent)):
    raise ValueError("The spill bounds must be finite.")
if np.any(extent < 0):
    raise ValueError("The spill extents must be nonnegative.")

orientation = np.array([0.0, 0.0, 1.0, 0.0])
step = 0.01
xmin, ymin = position[:2] - extent[:2] / 2.0
xmax, ymax = position[:2] + extent[:2] / 2.0

xs = np.linspace(xmin, xmax, max(1, int(np.ceil((xmax - xmin) / step))) + 1)
ys = np.linspace(ymin, ymax, max(1, int(np.ceil((ymax - ymin) / step))) + 1)

goto_pose(np.array([xmin, ymin, 0.05]), orientation)
for z in np.linspace(0.05, 0.0, 6)[1:]:
    goto_pose(np.array([xmin, ymin, z]), orientation)

for row, y in enumerate(ys):
    row_xs = xs if row % 2 == 0 else xs[::-1]
    for x in row_xs:
        goto_pose(np.array([x, y, 0.0]), orientation)

for z in np.linspace(0.0, 0.05, 6)[1:]:
    goto_pose(np.array([x, y, z]), orientation)
