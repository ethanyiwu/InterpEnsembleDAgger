def program(robot):
    for description, select_plate in (("white mug", max),
                                      ("yellow and white mug", min)):
        for _ in range(6):
            objects = robot.objects()
            plate = select_plate((o for o in objects if o.category == "plate"),
                                 key=lambda o: o.pos[1])
            mug = next(o for o in objects
                       if o.category == "mug" and o.description == description)

            dx, dy, dz = (a - b for a, b in zip(mug.pos, plate.pos))
            height = (mug.size[2] + plate.size[2]) / 2
            if (dx**2 + dy**2 < (min(plate.size[:2]) / 3)**2
                    and abs(dz - height) < min(0.012, plate.size[2] / 2)):
                break

            try:
                robot.grasp(mug)
            except PrimitiveError:
                continue
            robot.place_on(plate)
            break
