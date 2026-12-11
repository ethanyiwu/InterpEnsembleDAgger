def program(robot):
    objs = robot.objects()

    def pick(color, cat):
        cands = [o for o in objs if o.category == cat]
        exact = [o for o in cands if color in o.description.lower().split()]
        return (exact or [o for o in cands if color in o.description.lower()])[0]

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
