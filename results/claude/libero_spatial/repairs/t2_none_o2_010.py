def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description.lower()] or \
            [o for o in objs if o.category == "bowl"]
    # The table center is not at the world origin; the gripper's start pose
    # sits above it, so pick the bowl closest to the gripper in xy.
    gx, gy, _ = robot.gripper_pos()
    bowl = min(bowls, key=lambda o: math.hypot(o.pos[0] - gx, o.pos[1] - gy))
    plate = next(o for o in objs if o.category == "plate")
    for attempt in range(3):
        try:
            robot.grasp(bowl)
            break
        except PrimitiveError:
            if attempt == 2:
                raise
    robot.place_on(plate)
