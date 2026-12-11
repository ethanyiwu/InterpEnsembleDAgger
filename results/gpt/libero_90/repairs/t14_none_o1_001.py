def program(robot):
    objects = robot.objects()
    bowls = sorted(
        (o for o in objects if o.category == "bowl" and "black" in o.description.lower()),
        key=lambda o: o.pos[1],
    )
    plate = next(o for o in objects if o.category == "plate")

    if len(bowls) == 3:
        def spacing_score(ordered, axis):
            a, b, c = (o.pos[axis] for o in ordered)
            near, far = sorted((b - a, c - b))
            return near * (near / far) if far else 0

        by_x = sorted(bowls, key=lambda o: o.pos[0])
        if spacing_score(by_x, 0) > spacing_score(bowls, 1):
            bowls = by_x

    robot.grasp(bowls[len(bowls) // 2])
    robot.place_on(plate)
