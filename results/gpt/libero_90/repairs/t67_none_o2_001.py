def program(robot):
    for _ in range(2):
        objects = robot.objects()
        mug = next(o for o in objects if o.category == "mug"
                   and o.description.strip().lower() == "white mug")
        plate = max((o for o in objects if o.category == "plate"),
                    key=lambda o: o.pos[1])

        if (abs(mug.pos[0] - plate.pos[0]) <= plate.size[0] / 2
                and abs(mug.pos[1] - plate.pos[1]) <= plate.size[1] / 2
                and mug.pos[2] - mug.size[2] / 2 >= plate.pos[2]):
            return

        robot.grasp(mug)
        robot.place_on(plate)
