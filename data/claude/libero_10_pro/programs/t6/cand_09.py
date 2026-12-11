def program(robot):
    objs = robot.objects()

    def find(*words):
        for o in objs:
            d = o.description.lower()
            if all(w in d for w in words):
                return o
        raise ValueError("object not found: " + " ".join(words))

    plate = find("plate")
    mug = find("white", "mug")
    pudding = find("chocolate", "pudding")

    def grasp_retry(o, tries=4):
        for i in range(tries):
            try:
                robot.grasp(o)
                return
            except PrimitiveError:
                if i == tries - 1:
                    raise

    grasp_retry(mug)
    robot.place_on(plate)

    grasp_retry(pudding)
    gap = plate.size[1] / 2 + math.hypot(pudding.size[0], pudding.size[1]) / 2 + 0.04
    robot.place_at(plate.pos[0], plate.pos[1] - gap)
