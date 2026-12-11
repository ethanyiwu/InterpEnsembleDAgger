def program(robot):
    left, right = sorted(
        (o for o in robot.objects() if o.category == "plate"),
        key=lambda o: o.pos[1],
        reverse=True,
    )
    targets = (( "white mug", left), ("yellow and white mug", right))

    for attempt in range(3):
        moved = False
        for description, plate in targets:
            mug = next(
                o for o in robot.objects()
                if o.category == "mug" and o.description == description
            )
            x, y, z = mug.pos
            px, py, pz = plate.pos
            dx, dy, dz = plate.size
            if (attempt and abs(x - px) < dx / 2 and abs(y - py) < dy / 2
                    and z - mug.size[2] / 2 >= pz - dz / 2 - 0.005):
                continue
            robot.grasp(mug)
            robot.place_on(plate)
            moved = True
        if not moved:
            break
