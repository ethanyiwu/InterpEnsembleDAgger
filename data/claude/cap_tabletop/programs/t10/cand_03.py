def program(robot):
    objs = robot.objects()
    block = next(o for o in objs if o.category == "block" and "red" in o.description)
    bowls = [o for o in objs if o.category == "bowl"]
    bx, by = block.pos[0], block.pos[1]
    target = min(bowls, key=lambda b: math.hypot(b.pos[0] - bx, b.pos[1] - by))
    robot.grasp(block)
    robot.place_on(target)
