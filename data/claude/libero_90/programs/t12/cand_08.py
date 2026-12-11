def program(robot):
    objs = robot.objects()
    plate = min((o for o in objs if "plate" in o.category), key=lambda o: o.size[2])
    bowls = sorted(
        (o for o in objs if "bowl" in o.description.lower() and "black" in o.description.lower()),
        key=lambda o: o.pos[0] - plate.pos[0],
        reverse=True,
    )
    target = bowls[0]
    for _ in range(3):
        try:
            robot.grasp(target)
            break
        except Exception:
            pass
    robot.place_on(plate)
