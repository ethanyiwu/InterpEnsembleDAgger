def program(robot):
    objs = robot.objects()
    plate = next(o for o in objs if o.category == "plate")
    mug = next(o for o in objs if o.category == "mug" and "white" in o.description.lower())

    robot.grasp(mug)
    robot.place_on(plate)

    puddings = [o for o in objs if "chocolate pudding" in o.description.lower()]
    offset = plate.size[1] / 2 + 0.03
    for p in puddings:
        half = max(p.size[0], p.size[1]) / 2
        y = plate.pos[1] - offset - half
        robot.grasp(p)
        robot.place_at(plate.pos[0], y)
        offset += 2 * half + 0.03
