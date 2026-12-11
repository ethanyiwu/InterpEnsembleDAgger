def program(robot):
    bowls = [o for o in robot.objects() if o.category == "bowl" and "black" in o.description]
    plate = next(o for o in robot.objects() if o.category == "plate")
    front = min(bowls, key=lambda o: o.pos[0])
    robot.grasp(front)
    robot.place_on(plate)
