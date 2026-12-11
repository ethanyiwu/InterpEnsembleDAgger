def program(robot):
    objs = robot.objects()
    plate = next(o for o in objs if o.category == "plate")
    mug = next(o for o in objs if o.category == "mug" and "white" in o.description.lower())
    pudding = next(o for o in objs if "pudding" in o.description.lower())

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
    offset = max(0.2, plate.size[1] / 2 + max(pudding.size[0], pudding.size[1]) / 2 + 0.1)
    robot.place_at(plate.pos[0], plate.pos[1] - offset)
