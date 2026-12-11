def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description.lower()] or \
            [o for o in objs if o.category == "bowl"]
    # The gripper is laterally centered on the table (y), but its x is offset toward the
    # robot's edge, so take the table-center x from the spread of objects instead.
    _, gy, _ = robot.gripper_pos()
    xs = [o.pos[0] for o in objs]
    cx = (min(xs) + max(xs)) / 2.0
    bowl = min(bowls, key=lambda o: math.hypot(o.pos[0] - cx, o.pos[1] - gy))
    plate = next(o for o in objs if o.category == "plate")
    for attempt in range(3):
        try:
            robot.grasp(bowl)
            break
        except PrimitiveError:
            if attempt == 2:
                raise
    robot.place_on(plate)
