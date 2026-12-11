def program(robot):
    objs = robot.objects()
    plate = next(o for o in objs if o.category == "plate")
    mugs = [o for o in objs if o.category == "mug"]
    mug = next((o for o in mugs if o.description.lower().strip() == "white mug"),
               next((o for o in mugs if "white" in o.description.lower()), mugs[0]))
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

    pick(mug)
    robot.place_on(plate)

    pick(pudding)
    robot.place_at(px - 0.022, py + 0.105)
