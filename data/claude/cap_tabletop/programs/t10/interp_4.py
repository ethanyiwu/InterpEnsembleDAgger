def program(robot):
    objs = robot.objects()
    block = next(o for o in objs if o.category == "block" and "red" in o.description)
    bowls = [o for o in objs if o.category == "bowl"]
    target = max(bowls, key=lambda b: b.pos[0])
    robot.grasp(block)
    robot.place_on(target)
