def program(robot):
    plates = sorted(
        (o for o in robot.objects() if o.category == "plate"),
        key=lambda o: o.pos[1],
        reverse=True,
    )
    for name, plate in (("white mug", plates[0]),
                        ("yellow and white mug", plates[-1])):
        px, py, pz = plate.pos
        dx, dy, dz = plate.size
        for _ in range(3):
            mug = next(o for o in robot.objects()
                       if o.category == "mug" and o.description == name)
            x, y, z = mug.pos
            if (abs(x - px) < dx / 2 and abs(y - py) < dy / 2
                    and abs(z - mug.size[2] / 2 - (pz + dz / 2)) < 0.01):
                break
            try:
                robot.grasp(mug)
            except PrimitiveError:
                continue
            robot.place_on(plate)
            break
