def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description.lower()] or \
            [o for o in objs if o.category == "bowl"]
    # "table center": the table is centered at the world origin (x=0, y=0);
    # the gripper's home pose is not a reliable reference for it
    bowl = min(bowls, key=lambda o: math.hypot(o.pos[0], o.pos[1]))
    plate = next(o for o in objs if o.category == "plate")
    for i in range(3):
        try:
            robot.grasp(bowl)
            break
        except PrimitiveError:
            if i == 2:
                raise
    robot.place_on(plate)
