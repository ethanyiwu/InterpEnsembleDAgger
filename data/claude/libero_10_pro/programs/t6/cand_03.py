def program(robot):
    objs = robot.objects()

    def find(*keys):
        for o in objs:
            d = o.description.lower()
            if all(k in d for k in keys):
                return o
        return None

    plate = find("plate")
    mug = find("white", "mug")
    pudding = find("chocolate", "pudding")

    def grasp(obj, tries=3):
        for i in range(tries):
            try:
                robot.grasp(obj)
                return
            except PrimitiveError:
                if i == tries - 1:
                    raise

    grasp(mug)
    robot.place_on(plate)

    # Right of the plate = negative y direction
    px, py, _ = plate.pos
    offset = plate.size[1] / 2 + max(pudding.size[0], pudding.size[1]) / 2 + 0.05
    grasp(pudding)
    robot.place_at(px, py - offset)
