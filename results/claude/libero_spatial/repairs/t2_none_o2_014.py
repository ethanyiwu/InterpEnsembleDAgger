def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description.lower()] or \
            [o for o in objs if o.category == "bowl"]
    # The table center is at the world origin in xy; the gripper's start pose
    # is offset toward the robot base, so it is not a reliable reference.
    bowl = min(bowls, key=lambda o: math.hypot(o.pos[0], o.pos[1]))
    plate = next(o for o in objs if o.category == "plate")
    for attempt in range(3):
        try:
            robot.grasp(bowl)
            break
        except PrimitiveError:
            if attempt == 2:
                raise
    robot.place_on(plate)
