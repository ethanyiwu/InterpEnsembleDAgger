def program(robot):
    def targets(description, side):
        objects = robot.objects()
        mug = next(o for o in objects if o.category == "mug" and o.description == description)
        plate = max((o for o in objects if o.category == "plate"), key=lambda o: side * o.pos[1])
        return mug, plate

    for description, side in (("white mug", 1), ("yellow and white mug", -1)):
        mug, plate = targets(description, side)
        robot.grasp(mug)
        robot.place_on(plate)

        mug, plate = targets(description, side)
        x, y, z = plate.pos
        dx, dy, dz = plate.size
        offset = ((mug.pos[0] - x) / (dx / 2)) ** 2 + ((mug.pos[1] - y) / (dy / 2)) ** 2
        if offset > 1 or mug.pos[2] - mug.size[2] / 2 <= z - dz / 2:
            robot.grasp(mug)
            robot.place_at(x, y)
