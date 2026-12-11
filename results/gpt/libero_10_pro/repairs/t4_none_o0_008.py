def program(robot):
    for _ in range(4):
        moved = False
        for description, side in (("white mug", -1), ("yellow and white mug", 0)):
            for direct in (False, True):
                objects = robot.objects()
                plate = sorted(
                    (obj for obj in objects if obj.category == "plate"),
                    key=lambda obj: obj.pos[1],
                )[side]
                mug = next(obj for obj in objects
                           if obj.category == "mug" and obj.description == description)

                centered = all(abs(mug.pos[i] - plate.pos[i]) < plate.size[i] / 4
                               for i in (0, 1))
                bottom = mug.pos[2] - mug.size[2] / 2 - plate.pos[2]
                half = plate.size[2] / 2
                if centered and -half <= bottom <= half + 0.01:
                    break

                for attempt in range(8):
                    try:
                        robot.grasp(mug)
                        break
                    except PrimitiveError:
                        if attempt == 7:
                            raise

                if direct:
                    robot.place_at(plate.pos[0], plate.pos[1])
                else:
                    robot.place_on(plate)
                moved = True

        if not moved:
            return
