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
    plate_half = max(plate.size[0], plate.size[1]) / 2
    pud_half = max(pudding.size[0], pudding.size[1]) / 2
    mug_half = max(mug.size[0], mug.size[1]) / 2
    offset = max(plate_half, mug_half) + pud_half + 0.02
    robot.place_at(plate.pos[0], plate.pos[1] - offset)
