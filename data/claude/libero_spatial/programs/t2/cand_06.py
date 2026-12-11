def program(robot):
    objs = robot.objects()
    plate = [o for o in objs if o.category == "plate"][0]
    candidates = sorted(
        (o for o in objs if "bowl" in o.description.lower() and o is not plate),
        key=lambda o: (("black" not in o.description.lower()), o.pos[0] ** 2 + o.pos[1] ** 2),
    )
    bowl = candidates[0]
    for attempt in range(3):
        try:
            robot.grasp(bowl)
            break
        except PrimitiveError:
            if attempt == 2:
                raise
    robot.place_on(plate)
