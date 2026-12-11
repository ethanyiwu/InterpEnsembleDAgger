def program(robot):
    fixtures = robot.fixtures()

    def scene():
        objects = robot.objects()
        mug = next(o for o in objects if o.category == "mug"
                   and "red" in o.description.lower().split())
        plate = max((o for o in objects if o.category == "plate"),
                    key=lambda o: (o.pos[1], -o.pos[0]))
        return mug, plate, [o for o in objects if o is not mug] + fixtures

    def seated(mug, plate):
        bottom = mug.pos[2] - mug.size[2] / 2
        return (all(abs(mug.pos[i] - plate.pos[i]) <= plate.size[i] / 4
                    for i in (0, 1))
                and -plate.size[2] / 4 < bottom - plate.pos[2]
                <= plate.size[2] / 2 + 0.02)

    def radius(o, i):
        return (mug.size[i] + o.size[i]) / 2 + 0.01

    def clear(a, b, destination=None):
        return all(o is destination or any(
            o.pos[i] < min(a[i], b[i]) - radius(o, i)
            or o.pos[i] > max(a[i], b[i]) + radius(o, i)
            for i in (0, 1)) for o in obstacles)

    mug, plate, obstacles = scene()
    if seated(mug, plate):
        return

    start, goal = mug.pos[:2], plate.pos[:2]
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

    for _, via in sorted(set(routes)) + [(float("inf"), None)]:
        if via is not None:
            points = (mug.pos[:2],) + via
            if not (all(clear(a, b) for a, b in zip(points, points[1:]))
                    and clear(points[-1], plate.pos[:2], plate)):
                continue
        try:
            for point in via or ():
                if point != mug.pos[:2]:
                    robot.grasp(mug)
                    robot.place_at(*point)
                    mug, plate, obstacles = scene()
            robot.grasp(mug)
            robot.place_on(plate)
        except PrimitiveError:
            pass

        mug, plate, obstacles = scene()
        if seated(mug, plate):
            return

    raise PrimitiveError("Could not put the red mug on the left plate")
