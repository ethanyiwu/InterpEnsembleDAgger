def program(robot):
    def overlap(p, item, other, margin=0.02):
        return all(abs(p[i] - other.pos[i]) <
                   (item.size[i] + other.size[i]) / 2 + margin for i in (0, 1))

    def path(a, b):
        return [tuple(a[k] + (b[k] - a[k]) * i / 16 for k in (0, 1))
                for i in range(17)]

    parking = {}
    for _ in range(16):
        objects = robot.objects()
        mug = next(o for o in objects if o.category == "mug"
                   and "red" in o.description.lower().split())
        plate = max((o for o in objects if o.category == "plate"),
                    key=lambda o: o.pos[1])
        if (all(abs(mug.pos[i] - plate.pos[i]) <= plate.size[i] / 2 for i in (0, 1))
                and abs(mug.pos[2] - plate.pos[2]
                        - (mug.size[2] + plate.size[2]) / 2) <= 0.01):
            return

        try:
            robot.grasp(mug)
        except PrimitiveError:
            pass
        else:
            robot.place_on(plate)
            return

        obstacles = objects + robot.fixtures()
        route = path(mug.pos, plate.pos)
        blockers = [o for o in objects if o is not mug and o is not plate
                    and (overlap(plate.pos, plate, o, 0.05)
                         or any(overlap(p, mug, o) for p in route))]
        for item in blockers + [mug]:
            x, y, _ = item.pos
            tried = parking.setdefault((item.description, item.pos), set())
            if len(tried) >= 2:
                continue

            def rank(p):
                distance = (p[0] - x) ** 2 + (p[1] - y) ** 2
                if item is not mug:
                    return 0, distance
                crossings = sum(any(overlap(q, mug, o) for q in leg)
                                for leg in (path(mug.pos, p), path(p, plate.pos))
                                for o in obstacles if o is not mug and o is not plate)
                return crossings, distance

            spots = ((x + i * 0.04, y + j * 0.04)
                     for i in range(-8, 9) for j in range(-8, 9))
            spot = min((p for p in spots if p not in tried
                        and (item.category != "plate" or p[1] < plate.pos[1])
                        and all(o is item or not overlap(
                            p, item, o, 0.05 if o is plate else 0.03) for o in obstacles)
                        and (item is mug or not any(overlap(q, item, mug) for q in route))),
                       key=rank, default=None)
            if spot is None:
                continue
            tried.add(spot)
            try:
                robot.grasp(item)
            except PrimitiveError:
                continue
            robot.place_at(*spot)
            break
