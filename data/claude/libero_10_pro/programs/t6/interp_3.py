def program(robot):
    objs = robot.objects()
    def find(cat, word):
        return next(o for o in objs if o.category == cat and word in o.description)
    plate = next(o for o in objs if o.category == "plate")
    mug = find("mug", "white")
    pudding = next(o for o in objs if "pudding" in o.description)

    robot.grasp(mug)
    robot.place_on(plate)

    others = [o for o in objs if o is not pudding and o is not mug and o is not plate]
    px, py = plate.pos[0], plate.pos[1]
    base = plate.size[1] / 2 + max(pudding.size[:2]) / 2 + 0.05

    def clear(x, y):
        for o in others:
            if abs(o.pos[0] - x) < (o.size[0] + pudding.size[0]) / 2 + 0.03 and \
               abs(o.pos[1] - y) < (o.size[1] + pudding.size[1]) / 2 + 0.03:
                return False
        return True

    target = (px, py - base)
    for dy in (0.0, 0.05, 0.1):
        for dx in (0.0, -0.08, 0.08, -0.15, 0.15):
            x, y = px + dx, py - base - dy
            if clear(x, y):
                target = (x, y)
                break
        else:
            continue
        break

    robot.grasp(pudding)
    robot.place_at(*target)
