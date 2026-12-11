def program(robot):
    objs = robot.objects()
    block = next(o for o in objs if o.category == "block" and "red" in o.description.lower())
    bowls = [o for o in objs if o.category == "bowl"]
    bowl = min(bowls, key=lambda b: math.hypot(b.pos[0] - block.pos[0], b.pos[1] - block.pos[1]))
    for _ in range(3):
        try:
            robot.grasp(block)
            break
        except PrimitiveError:
            continue
    robot.place_on(bowl)
