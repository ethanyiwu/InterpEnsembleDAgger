def program(robot):
    for _ in range(3):
        for description, left in (("white mug", True), ("yellow and white mug", False)):
            objects = robot.objects()
            plates = [obj for obj in objects if obj.category == "plate"]
            plate = (max if left else min)(plates, key=lambda obj: obj.pos[1])
            mug = next(obj for obj in objects
                       if obj.category == "mug" and obj.description == description)

            dx, dy, dz = (a - b for a, b in zip(mug.pos, plate.pos))
            resting_height = (mug.size[2] + plate.size[2]) / 2
            if (dx**2 + dy**2 < (min(plate.size[:2]) / 3)**2
                    and abs(dz - resting_height) < 0.012):
                continue

            try:
                robot.grasp(mug)
            except PrimitiveError:
                continue
            robot.place_on(plate)
