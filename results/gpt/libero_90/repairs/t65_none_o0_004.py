def program(robot):
    def scene():
        objects = robot.objects()
        mug = next(o for o in objects if o.category == "mug"
                   and "red" in o.description.lower().split())
        plate = max((o for o in objects if o.category == "plate"),
                    key=lambda o: o.pos[1])
        return objects, mug, plate

    def done():
        return (all(abs(mug.pos[i] - plate.pos[i]) <= plate.size[i] / 4
                    for i in (0, 1))
                and mug.pos[2] - mug.size[2] / 2 > plate.pos[2] - plate.size[2] / 4)

    def move(point=None):
        nonlocal objects, mug, plate
        try:
            robot.grasp(mug)
            if point is None:
                robot.place_on(plate)
            else:
                robot.place_at(*point)
        except PrimitiveError:
            pass
        objects, mug, plate = scene()
        return done() if point is None else all(
            abs(mug.pos[i] - point[i]) < 0.01 for i in (0, 1))

    objects, mug, plate = scene()
    if done() or move():
        return

    fixtures = robot.fixtures()

    def clear(a, b, skip=None):
        return all(any(max(min(a[i], b[i]) - o.pos[i],
                           o.pos[i] - max(a[i], b[i]))
                       > (mug.size[i] + o.size[i]) / 2 + 0.01
                       for i in (0, 1))
                   for o in objects + fixtures if o is not mug and o is not skip)

    axes = [sorted(o.pos[i] for o in objects) for i in (0, 1)]
    for i in (0, 1):
        lanes = [mug.pos[i], plate.pos[i]] + [
            o.pos[i] + sign * ((mug.size[i] + o.size[i]) / 2 + 0.02)
            for o in objects + fixtures if o is not mug for sign in (-1, 1)]
        for lane in lanes:
            start, goal = mug.pos[:2], plate.pos[:2]
            a, b = list(start), list(goal)
            a[i] = b[i] = lane
            a, b = tuple(a), tuple(b)
            stages = [p for p, prev in ((a, start), (b, a)) if p != prev]
            if (stages and clear(start, a) and clear(a, b)
                    and clear(b, goal, plate)
                    and all(move(p) for p in stages) and move()):
                return

    xs, ys = [[a[0] + (a[-1] - a[0]) * k / 6 for k in range(7)] for a in axes]
    for x in xs:
        for y in ys:
            p = (x, y)
            if (clear(p, p) and any(abs(p[i] - mug.pos[i]) > mug.size[i] + 0.01
                                    for i in (0, 1))
                    and move(p) and move()):
                return
