def program(robot):
    left, right = sorted(
        (o for o in robot.objects() if o.category == "plate"),
        key=lambda o: o.pos[1], reverse=True,
    )
    for name, plate in (("white mug", left), ("yellow and white mug", right)):
        mug = next(o for o in robot.objects()
                   if o.category == "mug" and o.description == name)
        x, y, z = mug.pos
        px, py, pz = plate.pos
        if (abs(x - px) < plate.size[0] / 4
                and abs(y - py) < plate.size[1] / 4
                and pz <= z - mug.size[2] / 2 <= pz + plate.size[2]):
            continue
        robot.grasp(mug)
        robot.place_on(plate)
