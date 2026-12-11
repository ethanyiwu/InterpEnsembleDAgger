def program(robot):
    objs = robot.objects()
    bowls = sorted(
        (o for o in objs if "bowl" in o.description.lower()),
        key=lambda o: (0 if "black" in o.description.lower() else 1,
                       o.pos[0] ** 2 + o.pos[1] ** 2),
    )
    bowl = bowls[0]
    plate = min((o for o in objs if "plate" in o.category),
                key=lambda o: o.size[0] * o.size[1], default=None) or \
            next(o for o in objs if "plate" in o.description.lower())
    for attempt in range(3):
        try:
            robot.grasp(bowl)
            break
        except Exception:
            if attempt == 2:
                raise
    robot.place_on(plate)
