def program(robot):
    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    tray = next(o for o in objects if o.category == "tray")
    x, y, z = tray.pos
    dx, dy, dz = tray.size
    left = bowls[-1]
    stationary = [tuple(b.pos) for b in bowls[:-1]]

    def find_bowls():
        remaining = [o for o in robot.objects() if o.category == "bowl"]
        matched = []
        for pos in stationary:
            i = min(range(len(remaining)), key=lambda i: sum(
                (a - b) ** 2 for a, b in zip(remaining[i].pos, pos)))
            matched.append(remaining.pop(i))
        return matched[0], remaining[0]

    offset = max(0, dx - left.size[0]) / 4
    for point in (None, (x, y), (x + offset, y), (x - offset, y)):
        robot.grasp(left)
        if point is None:
            robot.place_on(tray)
        else:
            robot.place_at(*point)

        right, left = find_bowls()
        lx, ly, lz = left.pos
        if (abs(lx - x) < dx / 2 and abs(ly - y) < dy / 2
                and lz - left.size[2] / 2 < z + dz / 2):
            robot.grasp(right)
            robot.place_on(left)
            return

    raise RuntimeError("Could not settle the left bowl inside the tray")
