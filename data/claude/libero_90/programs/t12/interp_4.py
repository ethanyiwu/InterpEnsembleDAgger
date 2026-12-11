def program(robot):
    cab = next(f for f in robot.fixtures() if f.category == "cabinet" or "cabinet" in f.description)
    bowls = [o for o in robot.objects() if o.category == "bowl" and "black" in o.description]
    plate = next(o for o in robot.objects() if o.category == "plate")
    d = lambda o: math.hypot(o.pos[0] - cab.pos[0], o.pos[1] - cab.pos[1])
    bowl = min(bowls, key=d)
    robot.grasp(bowl)
    robot.place_on(plate)
