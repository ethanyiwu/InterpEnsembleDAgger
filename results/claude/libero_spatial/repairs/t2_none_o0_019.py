def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description.lower()] or \
            [o for o in objs if o.category == "bowl"]
    # Table center: x ~ 0 (world origin), y ~ gripper home lateral position.
    _, gy, _ = robot.gripper_pos()
    bowl = min(bowls, key=lambda o: math.hypot(o.pos[0], o.pos[1] - gy))
    plate = next(o for o in objs if o.category == "plate")
    for i in range(3):
        try:
            robot.grasp(bowl)
            break
        except PrimitiveError:
            if i == 2:
                raise
    robot.place_on(plate)
