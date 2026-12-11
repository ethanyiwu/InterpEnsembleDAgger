def program(robot):
    objs = robot.objects()
    bowl = next(o for o in objs if o.category == "bowl" and "pink" in o.description)
    blocks = [o for o in objs if o.category == "block" and "green" in o.description]
    for b in blocks:
        robot.grasp(b)
        robot.place_on(bowl)
