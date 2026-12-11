def program(robot):
    for name, side in (("white mug", 1), ("yellow and white mug", -1)):
        use_coordinates = False
        for _ in range(6):
            objects = robot.objects()
            plate = max(
                (obj for obj in objects if obj.category == "plate"),
                key=lambda obj: side * obj.pos[1],
            )
            mug = next(
                obj for obj in objects
                if obj.category == "mug" and obj.description == name
            )
            bottom = mug.pos[2] - mug.size[2] / 2
            if abs(bottom - plate.pos[2]) < plate.size[2] / 2 + 0.01 and all(
                abs(mug.pos[i] - plate.pos[i]) < plate.size[i] / 2
                for i in (0, 1)
            ):
                break
            try:
                robot.grasp(mug)
            except PrimitiveError:
                continue
            if use_coordinates:
                robot.place_at(plate.pos[0], plate.pos[1])
            else:
                robot.place_on(plate)
                use_coordinates = True
