def program(robot):
    for name, side in (("white mug", -1), ("yellow and white mug", 1)):
        use_coordinates = False
        for _ in range(4):
            objects = robot.objects()
            plate = min((o for o in objects if o.category == "plate"),
                        key=lambda o: side * o.pos[1])
            mug = next(o for o in objects
                       if o.category == "mug" and o.description == name)

            px, py, pz = plate.pos
            dx, dy, dz = plate.size
            x, y, z = mug.pos
            if (abs(x - px) < dx / 2 and abs(y - py) < dy / 2
                    and abs(z - mug.size[2] / 2 - (pz + dz / 2)) < 0.01):
                break

            try:
                robot.grasp(mug)
            except PrimitiveError:
                continue

            if use_coordinates:
                robot.place_at(px, py)
            else:
                robot.place_on(plate)
            use_coordinates = not use_coordinates
