def program(robot):
    objs = robot.objects()
    plate = [o for o in objs if "plate" in o.description.lower()][0]
    bowls = sorted(
        (o for o in objs if o.description.lower() == "black bowl"),
        key=lambda o: -o.pos[0],
    )
    target = bowls[0]
    for attempt in range(3):
        try:
            robot.grasp(target)
            break
        except PrimitiveError:
            if attempt == 2:
                raise
    robot.place_on(plate)
