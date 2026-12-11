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

    def snap(v, g=0.05):
        return round(v / g) * g

    pick(mug)
    robot.place_on(plate)

    pick(pudding)
    robot.place_at(snap(plate.pos[0]), snap(plate.pos[1] + 0.1))
