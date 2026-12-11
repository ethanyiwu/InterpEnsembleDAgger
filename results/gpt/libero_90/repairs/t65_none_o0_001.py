def program(robot):
    objects = robot.objects()
    for _ in range(3):
        mug = next(o for o in objects
                   if o.category == "mug" and "red" in o.description.lower().split())
        plate = max((o for o in objects if o.category == "plate"),
                    key=lambda o: o.pos[1])
        robot.grasp(mug)
        robot.place_on(plate)

        objects = robot.objects()
        mug = next(o for o in objects
                   if o.category == "mug" and "red" in o.description.lower().split())
        plate = max((o for o in objects if o.category == "plate"),
                    key=lambda o: o.pos[1])
        if (all(abs(mug.pos[i] - plate.pos[i]) <= plate.size[i] / 4
                for i in (0, 1))
                and mug.pos[2] - mug.size[2] / 2 > plate.pos[2] - plate.size[2] / 4):
            return
