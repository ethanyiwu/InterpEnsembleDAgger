def program(robot):
    objs = robot.objects()
    plate = next(o for o in objs if o.category == "plate")
    mug = next(o for o in objs if o.category == "mug" and "white" in o.description.lower()
               and "yellow" not in o.description.lower() and "red" not in o.description.lower()) \
        if any(o.category == "mug" and o.description.lower().strip() == "white mug" for o in objs) \
        else next(o for o in objs if o.category == "mug" and "white" in o.description.lower())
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
    step = 0.05
    x = round(plate.pos[0] / step) * step
    y = round((plate.pos[1] + 0.1) / step) * step
    robot.place_at(x, y)
