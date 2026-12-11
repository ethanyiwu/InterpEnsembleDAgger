def program(robot):
    objs = robot.objects()
    bowls = sorted(
        (o for o in objs if "bowl" in o.description.lower() and "black" in o.description.lower()),
        key=lambda o: -o.pos[0],
    )
    target = bowls[0]
    plates = [o for o in objs if "plate" in o.description.lower()]
    plate = min(plates, key=lambda o: o.size[2])
    for attempt in range(3):
        try:
            robot.grasp(target)
            break
        except PrimitiveError:
            if attempt == 2:
                raise
    robot.place_on(plate)
