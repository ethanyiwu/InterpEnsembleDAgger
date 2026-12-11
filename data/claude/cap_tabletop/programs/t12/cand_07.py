def program(robot):
    objs = robot.objects()
    def pick(color, cat):
        cands = [o for o in objs if o.category == cat and color in o.description.lower().split()]
        if not cands:
            cands = [o for o in objs if color in o.description.lower()]
        return cands[0]
    block = pick("red", "block")
    bowl = pick("green", "bowl")
    for attempt in range(3):
        try:
            robot.grasp(block)
            break
        except PrimitiveError:
            if attempt == 2:
                raise
    robot.place_on(bowl)
