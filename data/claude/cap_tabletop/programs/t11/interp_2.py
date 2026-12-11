def program(robot):
    objs = robot.objects()
    block = next(o for o in objs if o.category == "block" and "red" in o.description.lower())
    bowls = [o for o in objs if o.category == "bowl"]
    target = min(bowls, key=lambda b: math.hypot(b.pos[0], b.pos[1]))
    robot.grasp(block)
    robot.place_on(target)
