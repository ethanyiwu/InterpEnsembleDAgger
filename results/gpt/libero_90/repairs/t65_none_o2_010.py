def program(robot):
    def overlap(p, a, q, b, margin=0.02):
        return all(abs(p[i] - q[i]) < (a.size[i] + b.size[i]) / 2 + margin
                   for i in (0, 1))

    def crosses(start, end, item, pos, obstacle):
        return any(overlap(
            tuple(start[k] + (end[k] - start[k]) * t / 16 for k in (0, 1)),
            item, pos, obstacle) for t in range(17))

    tried = {}
    for _ in range(16):
        objects = robot.objects()
        mug = next(o for o in objects if o.category == "mug"
                   and "red" in o.description.lower().split())
        plate = min((o for o in objects if o.category == "plate"),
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

        others = [o for o in objects if o is not mug and o is not plate]
        obstacles = objects + robot.fixtures()
        blockers = [o for o in others if overlap(plate.pos, plate, o.pos, o, 0.05)
                    or crosses(mug.pos, plate.pos, mug, o.pos, o)]
        for item in blockers + [mug]:
            x, y, _ = item.pos
            attempts = tried.setdefault((item.description, item.pos), set())
            if len(attempts) >= 2:
                continue

            def rank(p):
                crossings = sum(crosses(a, b, mug, o.pos, o)
                                for a, b in ((mug.pos, p), (p, plate.pos))
                                for o in obstacles if o is not mug and o is not plate
                                ) if item is mug else 0
                return crossings, (p[0] - x) ** 2 + (p[1] - y) ** 2

            spots = ((x + i * 0.04, y + j * 0.04)
                     for i in range(-8, 9) for j in range(-8, 9))
            spot = min((p for p in spots if p not in attempts
                        and (item.category != "plate" or p[1] > plate.pos[1])
                        and all(o is item or not overlap(
                            p, item, o.pos, o, 0.05 if o is plate else 0.03)
                                for o in obstacles)
                        and (item is mug or not crosses(mug.pos, plate.pos, mug, p, item))),
                       key=rank, default=None)
            if spot is None:
                continue
            attempts.add(spot)
            try:
                robot.grasp(item)
            except PrimitiveError:
                continue
            robot.place_at(*spot)
            break
