def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = next(o for o in objects
               if o.category == "mug" and "white" in o.description.lower())
    robot.grasp(mug)
    robot.place_on(plate)

    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    pudding = next(o for o in objects if "chocolate pudding" in o.description.lower())
    x, y, _ = plate.pos
    hx, hy = pudding.size[0] / 2, pudding.size[1] / 2
    target_y = y - (plate.size[1] / 2 + hy + 0.006)

    for o in sorted(objects, key=lambda o: o.pos[1], reverse=True):
        if o is pudding or o is plate:
            continue
        clearance = o.size[1] / 2 + hy + 0.005
        if (abs(o.pos[0] - x) < o.size[0] / 2 + hx + 0.005
                and abs(o.pos[1] - target_y) < clearance):
            target_y = o.pos[1] - clearance

    robot.grasp(pudding)
    robot.place_at(x, target_y)
