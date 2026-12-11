def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description.lower()]
    plate = next(o for o in objs if o.category == "plate")
    bowls.sort(key=lambda o: o.pos[1])
    target = bowls[len(bowls) // 2]
    robot.grasp(target)
    robot.place_on(plate)
