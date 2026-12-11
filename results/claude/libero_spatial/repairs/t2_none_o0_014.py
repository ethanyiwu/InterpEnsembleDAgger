def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description.lower()] or \
            [o for o in objs if o.category == "bowl"]
    # "table center": the robot's home gripper pose sits over the table's center line,
    # which is more reliable than the object layout's bounding box
    gx, gy, _ = robot.gripper_pos()
    bowl = min(bowls, key=lambda o: math.hypot(o.pos[0] - gx, o.pos[1] - gy))
    plate = next(o for o in objs if o.category == "plate")
    for i in range(3):
        try:
            robot.grasp(bowl)
            break
        except PrimitiveError:
            if i == 2:
                raise
    robot.place_on(plate)
