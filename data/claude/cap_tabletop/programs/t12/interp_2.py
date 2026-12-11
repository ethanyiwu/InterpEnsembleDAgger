def program(robot):
    objs = robot.objects()
    blocks = [o for o in objs if o.category == "block" and "red" in o.description.lower()]
    bowls = [o for o in objs if o.category == "bowl" and "green" in o.description.lower()]
    best = min(((b, w) for b in blocks for w in bowls),
               key=lambda p: math.hypot(p[0].pos[0] - p[1].pos[0], p[0].pos[1] - p[1].pos[1]))
    block, bowl = best
    robot.grasp(block)
    robot.place_on(bowl)
