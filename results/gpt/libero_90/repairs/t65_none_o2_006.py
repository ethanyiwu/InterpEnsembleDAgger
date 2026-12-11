def program(robot):
    def overlaps(x, y, item, other, margin):
        return all(abs(p - q) < (a + b) / 2 + margin
                   for p, q, a, b in zip((x, y), other.pos, item.size, other.size))

    for attempt in range(4):
        objects = robot.objects()
        mug = next(o for o in objects if o.category == "mug"
                   and "red" in o.description.lower().split())
        plate = max((o for o in objects if o.category == "plate"),
                    key=lambda o: o.pos[1])
        px, py, pz = plate.pos
        mx, my, mz = mug.pos
        if (abs(mx - px) <= plate.size[0] / 2
                and abs(my - py) <= plate.size[1] / 2
                and abs(mz - mug.size[2] / 2 - pz) <= plate.size[2] / 2 + 0.01):
            return

        if attempt:
            obstacles = objects + robot.fixtures()
            for item in objects:
                if item is mug or item is plate or not overlaps(px, py, plate, item, 0.05):
                    continue
                ix, iy, _ = item.pos
                xs = [o.pos[0] for o in objects] + [ix - 0.08, ix + 0.08]
                ys = [o.pos[1] for o in objects] + [iy - 0.08, iy + 0.08]
                spot = min(((x, y) for x in xs for y in ys
                            if (item.category != "plate" or y < py)
                            and all(o is item or not overlaps(
                                x, y, item, o, 0.05 if o is plate else 0.01)
                                    for o in obstacles)),
                           key=lambda p: (p[0] - ix) ** 2 + (p[1] - iy) ** 2,
                           default=None)
                if spot is not None:
                    try:
                        robot.grasp(item)
                    except PrimitiveError:
                        continue
                    robot.place_at(*spot)
                    break

        try:
            robot.grasp(mug)
        except PrimitiveError:
            continue
        robot.place_on(plate)
