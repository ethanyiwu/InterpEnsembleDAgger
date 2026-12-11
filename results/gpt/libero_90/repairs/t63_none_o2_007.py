def program(robot):
    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    tray = next(o for o in objects if o.category == "tray")
    tray_xy = tuple(tray.pos[:2])
    left_start = tuple(bowls[-1].pos[:2])

    def in_tray(pos):
        return all(abs(pos[i] - tray_xy[i]) <= tray.size[i] / 2
                   for i in range(2))

    for attempt in range(5):
        if in_tray(bowls[0].pos):
            break
        positions = [tuple(bowl.pos) for bowl in bowls]
        if in_tray(bowls[-1].pos) and not in_tray(left_start):
            robot.grasp(bowls[-1])
            robot.place_at(*left_start)
        else:
            robot.grasp(bowls[0])
            if attempt == 0:
                robot.place_on(tray)
            else:
                robot.place_at(*tray_xy)

        seen = [o for o in robot.objects() if o.category == "bowl"]
        pairs = sorted((math.dist(pos, bowl.pos), i, j)
                       for i, pos in enumerate(positions)
                       for j, bowl in enumerate(seen))
        matched, used = {}, set()
        for _, i, j in pairs:
            if i not in matched and j not in used:
                matched[i] = seen[j]
                used.add(j)
        bowls = [matched[i] for i in range(len(positions))]

    if not in_tray(bowls[0].pos):
        raise RuntimeError("The right bowl did not reach the tray")
    robot.grasp(bowls[-1])
    robot.place_on(bowls[0])
