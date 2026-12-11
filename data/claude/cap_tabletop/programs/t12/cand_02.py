def program(robot):
    objs = robot.objects()

    def find(color, cat):
        cands = [o for o in objs if o.category == cat and color in o.description.lower()]
        if not cands:
            cands = [o for o in objs if cat in o.description.lower() and color in o.description.lower()]
        return cands[0]

    block = find("red", "block")
    bowl = find("green", "bowl")

    for _ in range(3):
        try:
            robot.grasp(block)
            break
        except PrimitiveError:
            continue
    robot.place_on(bowl)
