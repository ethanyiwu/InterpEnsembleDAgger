def program(robot):
    objs = robot.objects()
    plate = next(o for o in objs if o.category == "plate")
    mugs = [o for o in objs if o.category == "mug" and "white" in o.description.lower()]
    mug = next((o for o in mugs if o.description.lower() == "white mug"), mugs[0])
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
    plate_half_y = plate.size[1] / 2
    pud_half_y = max(pudding.size[0], pudding.size[1]) / 2
    offset = plate_half_y + pud_half_y + 0.02
    # y points left, so "right of the plate" is negative y
    robot.place_at(plate.pos[0], plate.pos[1] - offset)
