def program(robot):
    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    right, left = bowls[0], bowls[-1]
    tray = next(o for o in objects if o.category == "tray")
    hx = max(right.size[0], left.size[0]) / 2
    hy = max(right.size[1], left.size[1]) / 2
    eps = 1e-6
    xmin = tray.pos[0] - tray.size[0] / 2 + hx + eps
    xmax = tray.pos[0] + tray.size[0] / 2 - hx - eps
    ymin = tray.pos[1] - tray.size[1] / 2 + hy + eps
    ymax = tray.pos[1] + tray.size[1] / 2 - hy - eps
    px, py = left.pos[:2]
    xs = {xmin, xmax, max(xmin, min(xmax, px))}
    ys = {ymin, ymax, max(ymin, min(ymax, py))}
    blocked = []
    for o in objects:
        if o is right or o is left or o is tray:
            continue
        a = o.pos[0] - o.size[0] / 2 - hx - eps
        b = o.pos[0] + o.size[0] / 2 + hx + eps
        c = o.pos[1] - o.size[1] / 2 - hy - eps
        d = o.pos[1] + o.size[1] / 2 + hy + eps
        blocked.append((a, b, c, d))
        xs.update((max(xmin, min(xmax, a)), max(xmin, min(xmax, b))))
        ys.update((max(ymin, min(ymax, c)), max(ymin, min(ymax, d))))
    x, y = min(
        ((x, y) for x in xs for y in ys
         if xmin <= x <= xmax and ymin <= y <= ymax
         and not any(a < x < b and c < y < d for a, b, c, d in blocked)),
        key=lambda p: ((p[0] - px) ** 2 + (p[1] - py) ** 2, p)
    )
    robot.grasp(right)
    robot.place_on(left)
    robot.grasp(left)
    robot.place_at(x, y)
