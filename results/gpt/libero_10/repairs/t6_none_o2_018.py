def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = next(o for o in objects if o.category == "mug"
               and "white" in o.description.lower())
    robot.grasp(mug)
    robot.place_on(plate)

    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    pudding = next(o for o in objects if "chocolate pudding" in o.description.lower())
    x, y, _ = plate.pos
    offset = (plate.size[1] + pudding.size[1]) / 2 + 0.02
    target_y = y - offset
    if any(
        o is not pudding
        and abs(o.pos[0] - x) < (o.size[0] + pudding.size[0]) / 2 + 0.005
        and abs(o.pos[1] - target_y) < (o.size[1] + pudding.size[1]) / 2 + 0.005
        for o in objects
    ):
        target_y = y - max(0.16, offset)
    robot.grasp(pudding)
    robot.place_at(x, target_y)
