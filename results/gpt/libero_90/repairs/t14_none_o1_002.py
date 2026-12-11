def program(robot):
    objects = robot.objects()
    bowls = sorted(
        (o for o in objects if o.category == "bowl" and "black" in o.description.lower()),
        key=lambda o: o.pos[1],
    )
    plate = next(o for o in objects if o.category == "plate")

    target = bowls[len(bowls) // 2]
    if len(bowls) == 3:
        x = sum(o.pos[0] for o in bowls) / 3
        y = sum(o.pos[1] for o in bowls) / 3
        target = min(bowls, key=lambda o: (o.pos[0] - x)**2 + (o.pos[1] - y)**2)

    robot.grasp(target)
    robot.place_on(plate)
