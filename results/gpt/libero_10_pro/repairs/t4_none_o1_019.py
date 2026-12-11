def program(robot):
    targets = (("white mug", max), ("yellow and white mug", min))
    use_center = {name: False for name, _ in targets}

    for _ in range(24):
        complete = True
        for name, side in targets:
            objects = robot.objects()
            plate = side((o for o in objects if o.category == "plate"),
                         key=lambda o: o.pos[1])
            mug = next(o for o in objects
                       if o.category == "mug" and o.description == name)

            bottom = mug.pos[2] - mug.size[2] / 2
            half_height = plate.size[2] / 2
            if (plate.pos[2] - half_height / 2 < bottom
                    <= plate.pos[2] + half_height + 0.01
                    and all(abs(mug.pos[i] - plate.pos[i]) < plate.size[i] / 2
                            for i in (0, 1))):
                continue

            complete = False
            try:
                robot.grasp(mug)
            except PrimitiveError:
                continue

            if use_center[name]:
                robot.place_at(*plate.pos[:2])
            else:
                robot.place_on(plate)
            use_center[name] = not use_center[name]

        if complete:
            return
