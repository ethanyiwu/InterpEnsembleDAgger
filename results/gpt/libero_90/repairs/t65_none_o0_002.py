def program(robot):
    def red_mug(objects):
        return next(o for o in objects
                    if o.category == "mug" and "red" in o.description.lower().split())

    def on_plate(mug):
        return (all(abs(mug.pos[i] - plate.pos[i]) <= plate.size[i] / 4
                    for i in (0, 1))
                and mug.pos[2] - mug.size[2] / 2 > plate.pos[2] - plate.size[2] / 4)

    objects = robot.objects()
    plate = max((o for o in objects if o.category == "plate"), key=lambda o: o.pos[1])
    mug = red_mug(objects)
    if on_plate(mug):
        return

    robot.grasp(mug)
    robot.place_on(plate)
    objects = robot.objects()
    mug = red_mug(objects)
    if on_plate(mug):
        return

    axes = [sorted(o.pos[i] for o in objects) for i in (0, 1)]
    xs, ys = [[a[0] + (a[-1] - a[0]) * k / 6 for k in range(7)] for a in axes]
    obstacles = objects + robot.fixtures()
    staging = next(((x, y) for x in xs for y in ys
                    if all(any(abs(p - o.pos[i]) > (mug.size[i] + o.size[i]) / 2 + 0.01
                               for i, p in enumerate((x, y))) for o in obstacles)), None)
    if staging is not None:
        robot.grasp(mug)
        robot.place_at(*staging)
        robot.grasp(red_mug(robot.objects()))
        robot.place_on(plate)
        mug = red_mug(robot.objects())
        if on_plate(mug):
            return

    robot.grasp(mug)
    robot.place_at(*plate.pos[:2])
