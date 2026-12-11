def program(robot):
    objs = robot.objects()

    def find(word, cat=None):
        for o in objs:
            if word in o.description.lower() and (cat is None or o.category == cat):
                return o
        return None

    plate = find("plate", "plate") or find("plate")
    mug = find("white mug") or find("white", "mug")
    pudding = find("pudding") or find("chocolate")

    def pick(o):
        for _ in range(3):
            try:
                robot.grasp(o)
                return
            except Exception:
                pass
        robot.grasp(o)

    pick(mug)
    robot.place_on(plate)

    pick(pudding)
    offset = plate.size[1] / 2 + max(pudding.size[0], pudding.size[1]) / 2 + 0.04
    robot.place_at(plate.pos[0], plate.pos[1] - offset)
