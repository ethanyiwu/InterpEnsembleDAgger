def program(robot):
    objects = robot.objects()
    mug = next(o for o in objects
               if o.category == "mug" and "red" in o.description.lower().split())
    plate = max((o for o in objects if o.category == "plate"),
                key=lambda o: o.pos[1])

    for _ in range(3):
        robot.grasp(mug)
        robot.place_on(plate)
        mug = next(o for o in robot.objects()
                   if o.category == "mug" and o.description == mug.description)
        if (abs(mug.pos[0] - plate.pos[0]) <= plate.size[0] / 2
                and abs(mug.pos[1] - plate.pos[1]) <= plate.size[1] / 2
                and mug.pos[2] - mug.size[2] / 2 >= plate.pos[2]):
            return
