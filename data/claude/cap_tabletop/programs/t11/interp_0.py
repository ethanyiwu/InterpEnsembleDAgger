def program(robot):
    objs = robot.objects()
    red = next(o for o in objs if o.category == "block" and "red" in o.description)
    bowls = [o for o in objs if o.category == "bowl"]
    target = min(bowls, key=lambda b: math.hypot(b.pos[0] - red.pos[0], b.pos[1] - red.pos[1]))
    robot.grasp(red)
    robot.place_on(target)
