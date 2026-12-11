def program(robot):
    objs = robot.objects()

    def find(*words):
        for o in objs:
            d = (o.category + " " + o.description).lower()
            if all(w in d for w in words):
                return o
        return None

    plate = find("plate")
    mug = find("white", "mug")
    pudding = find("chocolate") or find("pudding")

    def pick(o):
        for _ in range(3):
            try:
                robot.grasp(o)
                return
            except PrimitiveError:
                pass
        robot.grasp(o)

    pick(mug)
    robot.place_on(plate)

    pick(pudding)
    gap = (plate.size[1] + max(pudding.size[0], pudding.size[1])) / 2 + 0.05
    robot.place_at(plate.pos[0], plate.pos[1] - gap)
