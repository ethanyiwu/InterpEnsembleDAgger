def program(robot):
    plate = max((o for o in robot.objects() if o.category == "plate"),
                key=lambda o: o.pos[1])
    x, y, z = plate.pos
    inward_y = y - math.copysign(plate.size[1] / 8, y) if y else y

    for target_y in (None, None, y, inward_y):
        mug = next(o for o in robot.objects() if o.category == "mug"
                   and o.description.strip().lower() == "white mug")
        if (abs(mug.pos[0] - x) <= plate.size[0] / 2
                and abs(mug.pos[1] - y) <= plate.size[1] / 2
                and mug.pos[2] - mug.size[2] / 2 >= z):
            return

        robot.grasp(mug)
        if target_y is None:
            robot.place_on(plate)
        else:
            robot.place_at(x, target_y)
