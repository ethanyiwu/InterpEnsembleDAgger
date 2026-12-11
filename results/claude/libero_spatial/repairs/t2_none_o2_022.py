def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description.lower()] or \
            [o for o in objs if o.category == "bowl"]
    plate = next(o for o in objs if o.category == "plate")
    # Ignore bowls stacked on something (raised above the lowest bowl).
    zmin = min(o.pos[2] for o in bowls)
    on_table = [o for o in bowls if o.pos[2] - zmin < 0.02] or bowls
    # Estimate the table center from the layout of all objects, not the world origin.
    cx = sum(o.pos[0] for o in objs) / len(objs)
    cy = sum(o.pos[1] for o in objs) / len(objs)
    bowl = min(on_table, key=lambda o: math.hypot(o.pos[0] - cx, o.pos[1] - cy))
    for attempt in range(3):
        try:
            robot.grasp(bowl)
            break
        except PrimitiveError:
            if attempt == 2:
                raise
    robot.place_on(plate)
