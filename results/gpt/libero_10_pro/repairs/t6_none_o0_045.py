def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = min(
        (o for o in objects if o.category == "mug" and "white" in o.description.lower()),
        key=lambda o: o.description.strip().lower() != "white mug",
    )
    right_edge = min(o.pos[1] - o.size[1] / 2 for o in objects)
    mug_width = mug.size[1]
    robot.grasp(mug)
    robot.place_on(plate)

    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    pudding = next(o for o in objects if "chocolate pudding" in o.description.lower())
    x, y, _ = plate.pos
    dx, dy, _ = pudding.size
    gap = (max(plate.size[1], mug_width) + dy) / 2
    room = y - right_edge - dy / 2
    preferred = max(gap + 0.015, min(0.15, room))
    fallback = max(gap + 0.015, min(0.18, room))

    for offset in (preferred, gap + 0.015, gap + 0.01, gap + 0.005,
                   gap + 0.03, fallback, max(0.15, gap + 0.04),
                   max(0.18, gap + 0.04)):
        ty = y - offset
        for tx in (x, x - 0.04, x + 0.04):
            if all(
                abs(o.pos[0] - tx) >= (o.size[0] + dx) / 2 + 0.005
                or abs(o.pos[1] - ty) >= (o.size[1] + dy) / 2 + 0.005
                for o in objects if o is not pudding
            ):
                robot.grasp(pudding)
                robot.place_at(tx, ty)
                return
