def program(robot):
    objs = robot.objects()
    g = robot.gripper_pos()
    block = next(o for o in objs if o.category == "block" and "red" in o.description)
    bowls = [o for o in objs if o.category == "bowl"]
    target = min(bowls, key=lambda b: math.dist(b.pos, g))
    robot.grasp(block)
    robot.place_on(target)
