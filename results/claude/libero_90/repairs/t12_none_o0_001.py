def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description.lower()]
    plate = next(o for o in objs if o.category == "plate")
    gx, gy, _ = robot.gripper_pos()
    target = max(bowls, key=lambda o: math.hypot(o.pos[0] - gx, o.pos[1] - gy))
    for attempt in range(3):
        try:
            robot.grasp(target)
            break
        except PrimitiveError:
            if attempt == 2:
                raise
    robot.place_on(plate)
