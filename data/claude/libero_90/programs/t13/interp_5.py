def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl"]
    plate = next(o for o in objs if o.category == "plate")
    target = max(bowls, key=lambda o: o.pos[0])
    robot.grasp(target)
    robot.place_on(plate)
