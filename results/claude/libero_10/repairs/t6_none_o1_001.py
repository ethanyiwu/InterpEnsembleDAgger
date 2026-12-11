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

    px, py = plate.pos[0], plate.pos[1]
    half_plate = max(plate.size[0], plate.size[1]) / 2

    pick(pudding)
    offset = half_plate + pudding.size[1] / 2 + 0.04
    robot.place_at(px, py - offset)

    pick(mug)
    robot.place_on(plate)
