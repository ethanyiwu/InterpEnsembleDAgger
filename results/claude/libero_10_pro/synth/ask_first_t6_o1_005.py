def program(robot):
    objs = robot.objects()
    mugs = [o for o in objs if o.category == "mug" and "white" in o.description.lower()]
    mug = next((o for o in mugs if o.description.lower() == "white mug"), mugs[0])
    plate = next(o for o in objs if o.category == "plate")
    pudding = next(o for o in objs if "pudding" in o.description.lower())

    robot.grasp(mug)
    robot.place_on(plate)

    snap = lambda v: round(v / 0.05) * 0.05
    offset = plate.size[1] / 2 + pudding.size[1] / 2 + 0.02
    robot.grasp(pudding)
    robot.place_at(snap(plate.pos[0]), snap(plate.pos[1] + offset))
