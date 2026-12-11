def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description.lower()] or \
            [o for o in objs if o.category == "bowl"]
    # The home gripper pose sits over the table's center line laterally (y),
    # but its x is behind the table, so compare only the lateral offset.
    _, gy, _ = robot.gripper_pos()
    bowl = min(bowls, key=lambda o: abs(o.pos[1] - gy))
    plate = next(o for o in objs if o.category == "plate")
    for i in range(3):
        try:
            robot.grasp(bowl)
            break
        except PrimitiveError:
            if i == 2:
                raise
    robot.place_on(plate)
