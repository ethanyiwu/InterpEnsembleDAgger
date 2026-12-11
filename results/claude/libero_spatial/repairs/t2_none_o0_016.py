def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description.lower()] or \
            [o for o in objs if o.category == "bowl"]
    # The gripper's home pose is not a reliable reference for the table center.
    # Estimate the center as the centroid of all objects on the table instead.
    cx = sum(o.pos[0] for o in objs) / len(objs)
    cy = sum(o.pos[1] for o in objs) / len(objs)
    bowl = min(bowls, key=lambda o: math.hypot(o.pos[0] - cx, o.pos[1] - cy))
    plate = next(o for o in objs if o.category == "plate")
    for i in range(3):
        try:
            robot.grasp(bowl)
            break
        except PrimitiveError:
            if i == 2:
                raise
    robot.place_on(plate)
