def program(robot):
    objs = robot.objects()

    def find(word, cat=None):
        c = [o for o in objs if word in o.description.lower() and (cat is None or o.category == cat)]
        return c[0] if c else None

    plate = find("plate", "plate") or find("plate")
    mug = find("white mug", "mug") or find("white")
    pudding = find("chocolate pudding") or find("pudding")

    def grasp(o, tries=3):
        for i in range(tries):
            try:
                robot.grasp(o)
                return True
            except Exception:
                if i == tries - 1:
                    raise
        return False

    grasp(mug)
    robot.place_on(plate)

    offset = plate.size[1] / 2 + max(pudding.size[0], pudding.size[1]) / 2 + 0.04
    grasp(pudding)
    robot.place_at(plate.pos[0], plate.pos[1] - offset)
