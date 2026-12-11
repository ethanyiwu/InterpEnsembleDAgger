def program(robot):
    left, right = sorted(
        (o for o in robot.objects() if o.category == "plate"),
        key=lambda o: o.pos[1],
        reverse=True,
    )
    # The trace shows the placement targets. Check where the mugs settled.
    for _ in range(3):
        moved = False
        for name, plate in (("white mug", left), ("yellow and white mug", right)):
            mug = next(o for o in robot.objects()
                       if o.category == "mug" and o.description == name)
            x, y, z = mug.pos
            px, py, pz = plate.pos
            bottom = z - mug.size[2] / 2
            if (abs(x - px) < plate.size[0] / 4
                    and abs(y - py) < plate.size[1] / 4
                    and pz <= bottom <= pz + plate.size[2]):
                continue
            robot.grasp(mug)
            robot.place_on(plate)
            moved = True
        if not moved:
            break
