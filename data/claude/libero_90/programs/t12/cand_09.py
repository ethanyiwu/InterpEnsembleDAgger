def program(robot):
    objs = robot.objects()
    gx = robot.gripper_pos()[0]
    bowls = [o for o in objs if "bowl" in o.description.lower() and "black" in o.description.lower()]
    plate = [o for o in objs if "plate" in o.category.lower()][0]
    target = sorted(bowls, key=lambda o: o.pos[0] - gx)[-1]
    attempts = 0
    while attempts < 3:
        try:
            robot.grasp(target)
            break
        except PrimitiveError:
            attempts += 1
    robot.place_on(plate)
