def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = next(o for o in objects
               if o.category == "mug" and "white" in o.description.lower())
    robot.grasp(mug)
    robot.place_on(plate)

    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    pudding = next(o for o in objects
                   if "chocolate pudding" in o.description.lower())
    x, y, _ = plate.pos
    half_x, half_y = pudding.size[0] / 2, pudding.size[1] / 2
    target_y = y - max(0.16, plate.size[1] / 2 + half_y + 0.02)
    while any(
        o is not pudding
        and abs(o.pos[0] - x) < o.size[0] / 2 + half_x + 0.005
        and abs(o.pos[1] - target_y) < o.size[1] / 2 + half_y + 0.005
        for o in objects
    ):
        target_y -= 0.02

    robot.grasp(pudding)
    robot.place_at(x, target_y)
