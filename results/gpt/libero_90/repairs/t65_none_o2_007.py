def program(robot):
    def targets(objects):
        mug = next(o for o in objects if o.category == "mug"
                   and "red" in o.description.lower().split())
        plate = max((o for o in objects if o.category == "plate"),
                    key=lambda o: o.pos[1])
        return mug, plate

    def overlaps(x, y, item, other, margin):
        return (abs(x - other.pos[0]) < (item.size[0] + other.size[0]) / 2 + margin
                and abs(y - other.pos[1]) < (item.size[1] + other.size[1]) / 2 + margin)

    tried = set()
    for attempt in range(4):
        objects = robot.objects()
        mug, plate = targets(objects)
        mx, my, mz = mug.pos
        px, py, pz = plate.pos
        if (abs(mx - px) <= plate.size[0] / 2
                and abs(my - py) <= plate.size[1] / 2
                and abs(mz - pz - (mug.size[2] + plate.size[2]) / 2) <= 0.01):
            return

        if attempt:
            obstacles = objects + robot.fixtures()
            path = [(mx + (px - mx) * i / 8, my + (py - my) * i / 8)
                    for i in range(9)]
            for item in objects:
                if item is mug or item is plate:
                    continue
                if not (overlaps(px, py, plate, item, 0.05)
                        or any(overlaps(x, y, mug, item, 0.02) for x, y in path)):
                    continue

                ix, iy, _ = item.pos
                xs = [o.pos[0] for o in objects] + [ix - 0.12, ix + 0.12]
                ys = [o.pos[1] for o in objects] + [iy - 0.12, iy + 0.12]
                spot = min(
                    ((x, y) for x in xs for y in ys
                     if (item.pos, x, y) not in tried
                     and (item.category != "plate" or y < py)
                     and all(o is item or not overlaps(
                         x, y, item, o, 0.05 if o is plate else 0.02)
                             for o in obstacles)
                     and all(abs(x - ax) >= (item.size[0] + mug.size[0]) / 2 + 0.02
                             or abs(y - ay) >= (item.size[1] + mug.size[1]) / 2 + 0.02
                             for ax, ay in path)),
                    key=lambda p: ((p[0] - ix) ** 2 + (p[1] - iy) ** 2, p),
                    default=None)
                if spot is None:
                    continue
                tried.add((item.pos, *spot))
                try:
                    robot.grasp(item)
                except PrimitiveError:
                    continue
                robot.place_at(*spot)
                mug, plate = targets(robot.objects())
                break

        try:
            robot.grasp(mug)
        except PrimitiveError:
            continue
        robot.place_on(plate)
