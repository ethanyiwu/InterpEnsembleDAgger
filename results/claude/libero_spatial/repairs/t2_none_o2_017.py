def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description.lower()] or \
            [o for o in objs if o.category == "bowl"]
    # Neither the world origin nor the gripper start pose reliably marks the table
    # center; use the centroid of the objects laid out on the table instead.
    cx = sum(o.pos[0] for o in objs) / len(objs)
    cy = sum(o.pos[1] for o in objs) / len(objs)
    bowl = min(bowls, key=lambda o: math.hypot(o.pos[0] - cx, o.pos[1] - cy))
    plate = next(o for o in objs if o.category == "plate")
    for attempt in range(3):
        try:
            robot.grasp(bowl)
            break
        except PrimitiveError:
            if attempt == 2:
                raise
    robot.place_on(plate)
