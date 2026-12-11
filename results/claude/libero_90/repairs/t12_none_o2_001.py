def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description.lower()]
    plate = next(o for o in objs if o.category == "plate")
    target = min(bowls, key=lambda o: o.pos[0])
    for i in range(3):
        try:
            robot.grasp(target)
            break
        except PrimitiveError:
            if i == 2:
                raise
    robot.place_on(plate)
