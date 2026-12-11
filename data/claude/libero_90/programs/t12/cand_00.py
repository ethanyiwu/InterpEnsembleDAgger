def program(robot):
    bowls = [o for o in robot.objects() if o.category == "bowl" and "black" in o.description]
    plate = next(o for o in robot.objects() if o.category == "plate")
    target = max(bowls, key=lambda o: o.pos[0])
    robot.grasp(target)
    robot.place_on(plate)
