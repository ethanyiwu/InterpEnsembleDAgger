def program(robot):
    objs = robot.objects()
    box = next(o for o in objs if o.category == "cookie_box")
    plate = next(o for o in objs if o.category == "plate")
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description]
    bowl = min(bowls, key=lambda o: math.dist(o.pos, box.pos))
    robot.grasp(bowl)
    robot.place_on(plate)
