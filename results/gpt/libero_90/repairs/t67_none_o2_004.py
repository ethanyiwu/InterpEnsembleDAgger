def program(robot):
    objects = robot.objects()
    plate = min((o for o in objects if o.category == "plate"),
                key=lambda o: o.pos[1])
    mug = next(o for o in objects if o.category == "mug"
               and o.description.strip().lower() == "white mug")

    x, y, z = plate.pos
    mx, my, mz = mug.pos
    plate_top = z + plate.size[2] / 2
    mug_bottom = mz - mug.size[2] / 2
    if (abs(mx - x) <= plate.size[0] / 2
            and abs(my - y) <= plate.size[1] / 2
            and abs(mug_bottom - plate_top) <= 0.015):
        return

    robot.grasp(mug)
    robot.place_on(plate)
