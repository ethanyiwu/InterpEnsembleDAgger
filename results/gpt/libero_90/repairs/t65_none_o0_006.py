def program(robot):
    objects = robot.objects()
    mug = next(o for o in objects if o.category == "mug"
               and "red" in o.description.lower().split())
    plates = [o for o in objects if o.category == "plate"]
    plate = max(plates, key=lambda o: (o.pos[1], -o.pos[0]))

    if len(plates) == 2:
        low_x = min(plates, key=lambda o: o.pos[0])
        if (plate.pos[0] - low_x.pos[0] >= (plate.size[0] + low_x.size[0]) / 2
                and plate.pos[1] - low_x.pos[1] < (plate.size[1] + low_x.size[1]) / 2):
            plate = low_x

    start, goal = mug.pos[:2], plate.pos[:2]
    if (all(abs(start[i] - goal[i]) <= plate.size[i] / 4 for i in (0, 1))
            and mug.pos[2] - mug.size[2] / 2 > plate.pos[2] - plate.size[2] / 4):
        return

    obstacles = [o for o in objects + robot.fixtures() if o is not mug]

    def radius(o, i):
        return (mug.size[i] + o.size[i]) / 2 + 0.01

    def clear(a, b):
        return all(
            any(o.pos[i] < min(a[i], b[i]) - radius(o, i)
                or o.pos[i] > max(a[i], b[i]) + radius(o, i)
                for i in (0, 1))
            for o in obstacles if o is not plate or b != goal
        )

    routes = [(0, ())]
    for i in (0, 1):
        lanes = [start[i], goal[i]] + [
            o.pos[i] + sign * (radius(o, i) + 0.01)
            for o in obstacles for sign in (-1, 1)
        ]
        for lane in lanes:
            a, b = list(start), list(goal)
            a[i] = b[i] = lane
            via = tuple(p for p in (tuple(a), tuple(b)) if p != goal)
            cost = abs(lane - start[i]) + abs(lane - goal[i])
            routes.append((cost + abs(start[1 - i] - goal[1 - i]), via))

    here = start
    for _, via in sorted(routes) + [(float("inf"), None)]:
        points = (here,) + (via or ()) + (goal,)
        if via is not None and not all(clear(a, b) for a, b in zip(points, points[1:])):
            continue
        try:
            for point in via or ():
                if point != here:
                    robot.grasp(mug)
                    robot.place_at(*point)
                    here = point
            robot.grasp(mug)
            robot.place_on(plate)
            return
        except PrimitiveError:
            continue
