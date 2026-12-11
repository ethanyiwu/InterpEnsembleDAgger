def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description]
    plate = next(o for o in objs if o.category == "plate")
    bowl = min(bowls, key=lambda o: math.hypot(o.pos[0], o.pos[1]))
    for _ in range(3):
        try:
            robot.grasp(bowl)
            break
        except PrimitiveError:
            continue
    robot.place_on(plate)
