def program(robot):
    objs = robot.objects()
    block = next(o for o in objs if o.category == "block" and "red" in o.description)
    bowls = [o for o in objs if o.category == "bowl"]
    bx, by = block.pos[0], block.pos[1]
    bowl = min(bowls, key=lambda b: math.hypot(b.pos[0] - bx, b.pos[1] - by))
    for _ in range(3):
        try:
            robot.grasp(block)
            break
        except PrimitiveError:
            pass
    robot.place_on(bowl)
