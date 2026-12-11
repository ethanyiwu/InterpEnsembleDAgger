def program(robot):
    objs = robot.objects()

    def find(*words, cat=None):
        cands = [o for o in objs if (cat is None or o.category == cat)
                 and all(w in o.description.lower() for w in words)]
        return cands[0] if cands else None

    def grasp(o, tries=3):
        for i in range(tries):
            try:
                robot.grasp(o)
                return
            except PrimitiveError:
                if i == tries - 1:
                    raise

    plate = find("plate", cat="plate") or find("plate")
    mug = find("white", cat="mug") or find("white", "mug")
    pudding = find("chocolate", "pudding") or find("pudding")

    grasp(mug)
    robot.place_on(plate)

    px, py, _ = plate.pos
    half = max(pudding.size[0], pudding.size[1]) / 2
    offset = plate.size[1] / 2 + half + 0.05
    grasp(pudding)
    robot.place_at(px, py - offset)
