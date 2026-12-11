def program(robot):
    objs = robot.objects()
    plate = next(o for o in objs if o.category == "plate")
    mugs = [o for o in objs if o.category == "mug"]
    mug = next((o for o in mugs if o.description.lower() == "white mug"), None)
    if mug is None:
        mug = next(o for o in mugs if "white" in o.description.lower())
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

    tx, ty = 0.15, 0.10
    if (abs(tx - plate.pos[0]) < plate.size[0] / 2 + 0.02 and
            abs(ty - plate.pos[1]) < plate.size[1] / 2):
        ty = plate.pos[1] + plate.size[1] / 2 + 0.05

    pick(pudding)
    robot.place_at(tx, ty)
