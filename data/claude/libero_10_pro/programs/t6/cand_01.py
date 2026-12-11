def program(robot):
    objs = robot.objects()

    def find(name):
        return next(o for o in objs if name in o.description)

    def grasp(obj, tries=3):
        for i in range(tries):
            try:
                robot.grasp(obj)
                return
            except PrimitiveError:
                if i == tries - 1:
                    raise

    plate = next(o for o in objs if o.category == "plate")
    mug = find("white mug")
    pudding = find("chocolate pudding")

    grasp(mug)
    robot.place_on(plate)

    grasp(pudding)
    offset = plate.size[1] / 2 + max(pudding.size[0], pudding.size[1]) / 2 + 0.04
    robot.place_at(plate.pos[0], plate.pos[1] - offset)
