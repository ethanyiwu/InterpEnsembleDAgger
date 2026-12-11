def program(robot):
    objs = robot.objects()

    def find(desc, cat):
        cands = [o for o in objs if o.category == cat and o.description == desc]
        if not cands:
            cands = [o for o in objs if o.category == cat and all(w in o.description.split() for w in desc.split()[:-1])]
        return cands[0]

    block = find("red block", "block")
    bowl = find("green bowl", "bowl")

    for _ in range(3):
        try:
            robot.grasp(block)
            break
        except PrimitiveError:
            pass
    robot.place_on(bowl)
