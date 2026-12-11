def program(robot):
    objs = robot.objects()
    def pick(color, cat):
        cands = [o for o in objs if o.category == cat] or objs
        return max(cands, key=lambda o: (color in o.description.lower().split(),
                                         color in o.description.lower()))
    block = pick("red", "block")
    bowl = pick("green", "bowl")
    for _ in range(3):
        try:
            robot.grasp(block)
            break
        except PrimitiveError:
            continue
    robot.place_on(bowl)
