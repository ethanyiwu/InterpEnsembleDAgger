def program(robot):
    def scene():
        objects = robot.objects()
        mug = next(o for o in objects if o.category == "mug"
                   and "red" in o.description.lower().split())
        plate = max((o for o in objects if o.category == "plate"),
                    key=lambda o: o.pos[1])
        return objects, mug, plate

    def on_plate(mug, plate):
        return (all(abs(mug.pos[i] - plate.pos[i]) <= plate.size[i] / 4
                    for i in (0, 1))
                and mug.pos[2] - mug.size[2] / 2 > plate.pos[2] - plate.size[2] / 4)

    objects, mug, plate = scene()
    if on_plate(mug, plate):
        return
    robot.grasp(mug)
    robot.place_on(plate)

    objects, mug, plate = scene()
    if on_plate(mug, plate):
        return

    start, target = mug.pos[:2], plate.pos[:2]
    obstacles = [o for o in objects if o is not mug] + robot.fixtures()

    def clear(a, b, obstacles):
        return all(any(max(min(a[i], b[i]) - o.pos[i],
                           o.pos[i] - max(a[i], b[i]))
                       > (mug.size[i] + o.size[i]) / 2 + 0.01
                       for i in (0, 1)) for o in obstacles)

    toward_plate = [o for o in obstacles if o is not plate]
    corners = [(start[0], target[1]), (target[0], start[1])]
    stages = [p for p in corners if p != start
              and clear(start, p, obstacles) and clear(p, target, toward_plate)]

    axes = [sorted(o.pos[i] for o in objects) for i in (0, 1)]
    xs, ys = [[a[0] + (a[-1] - a[0]) * k / 6 for k in range(7)] for a in axes]
    fallback = next(((x, y) for x in xs for y in ys if (x, y) not in stages
                     and clear((x, y), (x, y), obstacles + [mug])), None)
    if fallback is not None:
        stages.append(fallback)

    for x, y in stages:
        robot.grasp(mug)
        robot.place_at(x, y)
        _, mug, plate = scene()
        robot.grasp(mug)
        robot.place_on(plate)
        _, mug, plate = scene()
        if on_plate(mug, plate):
            return
