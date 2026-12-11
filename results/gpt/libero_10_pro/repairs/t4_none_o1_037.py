def program(robot):
    def grasp(obj):
        for _ in range(8):
            try:
                robot.grasp(obj)
                return True
            except PrimitiveError:
                pass
        return False

    for name, side in (("white mug", -1), ("yellow and white mug", 0)):
        tried = set()
        for attempt in range(12):
            objects = robot.objects()
            plates = sorted((o for o in objects if o.category == "plate"),
                            key=lambda o: o.pos[1])
            plate = plates[side]
            mug = next(o for o in objects
                       if o.category == "mug" and o.description == name)

            bottom = mug.pos[2] - mug.size[2] / 2
            top = plate.pos[2] + plate.size[2] / 2
            if abs(bottom - top) < 0.015 and all(
                abs(mug.pos[i] - plate.pos[i]) < plate.size[i] / 2
                for i in (0, 1)
            ):
                break

            if attempt and attempt % 3 == 0:
                neighbor = plates[-2 if side == -1 else 1]
                mid = (plate.pos[1] + neighbor.pos[1]) / 2
                xs = sorted({o.pos[0] for o in objects},
                            key=lambda x: abs(x - plate.pos[0]))
                extra_xs = [plate.pos[0] + dx
                            for dx in (0.10, -0.10, 0.15, -0.15, 0.20, -0.20)]
                spot = next((
                    (x, y)
                    for columns in (xs, extra_xs)
                    for fraction in (0.65, 0.8, 0.5)
                    for y in (mid + fraction * (plate.pos[1] - mid),)
                    for x in columns
                    if (x, y) not in tried and all(
                        any(abs(p - o.pos[i]) >
                            (plate.size[i] + o.size[i]) / 2 + 0.01
                            for i, p in enumerate((x, y)))
                        for o in objects if o is not plate
                    )
                ), None)
                if spot is not None and grasp(plate):
                    tried.add(spot)
                    robot.place_at(*spot)
            elif grasp(mug):
                if attempt % 3 == 2:
                    robot.place_at(*plate.pos[:2])
                else:
                    robot.place_on(plate)
