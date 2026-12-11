def program(robot):
    def white_mug(objects):
        return next(o for o in objects
                    if o.category == "mug"
                    and o.description.strip().lower() == "white mug")

    objects = robot.objects()
    mug = white_mug(objects)
    plates = sorted((o for o in objects if o.category == "plate"),
                    key=lambda o: o.pos[1], reverse=True)

    for plate in plates:
        for _ in range(2):
            robot.grasp(mug)
            robot.place_on(plate)
            mug = white_mug(robot.objects())
            if all(abs(mug.pos[i] - plate.pos[i]) <=
                   (mug.size[i] + plate.size[i]) / 2 for i in (0, 1)):
                return
