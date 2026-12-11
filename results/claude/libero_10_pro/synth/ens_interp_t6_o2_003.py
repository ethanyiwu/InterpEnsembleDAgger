def program(robot):
    objs = robot.objects()
    mugs = [o for o in objs if o.category == "mug"]
    mug = next((o for o in mugs if o.description.lower() == "white mug"), None) \
        or next(o for o in mugs if "white" in o.description.lower())
    plate = next(o for o in objs if o.category == "plate")
    pudding = next(o for o in objs if "pudding" in o.description.lower())

    robot.grasp(mug)
    robot.place_on(plate)

    x, y = 0.150, 0.100
    px, py = plate.pos[0], plate.pos[1]
    if abs(x - px) < plate.size[0] / 2 + 0.04 and abs(y - py) < plate.size[1] / 2 + 0.03:
        y = py + plate.size[1] / 2 + 0.03
    robot.grasp(pudding)
    robot.place_at(x, y)
