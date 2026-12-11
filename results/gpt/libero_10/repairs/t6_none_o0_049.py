def program(robot):
    reported = None
    tried = set()

    def grid(x, y):
        x, y = round(10 * x), round(10 * y)
        for j in (0, -1, 1):
            for i in (0, -1, 1):
                yield (x + i) / 10, (y + j) / 10

    for _ in range(48):
        objects = robot.objects()
        plate = next(o for o in objects if o.category == "plate")
        pudding = next(o for o in objects
                       if "chocolate pudding" in o.description.lower())
        items = (plate, pudding)
        observed = [o.pos[:2] for o in items]
        if reported is None:
            positions = observed[:]
        else:
            for i in (0, 1):
                if observed[i] != reported[i]:
                    positions[i] = observed[i]
        reported = observed
        p, d = positions
        hx, hy = ((plate.size[k] + pudding.size[k]) / 2 for k in (0, 1))

        def beside(p, d):
            return abs(p[0] - d[0]) < hx and 0 <= p[1] - d[1] - hy <= 0.04

        if beside(p, d):
            mug = next(o for o in objects
                       if o.category == "mug" and "white" in o.description.lower())
            robot.grasp(mug)
            robot.place_on(plate)
            return

        def clear(i, xy, anchor):
            for other in objects:
                if other is items[i]:
                    continue
                pos = anchor if other is items[1 - i] else other.pos
                if all(abs(xy[k] - pos[k]) <
                       (items[i].size[k] + other.size[k]) / 2 + 0.002
                       for k in (0, 1)):
                    return False
            return True

        def targets(i, anchor):
            x, y = anchor
            sign = 1 - 2 * i
            yield from grid(x, y + sign * (hy + 0.015))
            for gap in (0.015, 0.03, 0.005):
                for offset in (0, -0.4, 0.4, -0.8, 0.8):
                    yield x + offset * hx, y + sign * (hy + gap)

        def placements(i, anchor):
            for xy in targets(i, anchor):
                pair = (xy, anchor) if i == 0 else (anchor, xy)
                if beside(*pair) and clear(i, xy, anchor):
                    yield xy

        def moves():
            for i in (1, 0):
                for xy in placements(i, positions[1 - i]):
                    yield i, xy
            for i in (0, 1):
                for xy in grid(*positions[i]):
                    if (xy != positions[i] and clear(i, xy, positions[1 - i])
                            and next(placements(1 - i, xy), None) is not None):
                        yield i, xy

        failed = set()
        for i, xy in moves():
            key = (p, d, i, xy)
            if key in tried or i in failed:
                continue
            tried.add(key)
            try:
                robot.grasp(items[i])
            except PrimitiveError:
                failed.add(i)
                continue
            robot.place_at(*xy)
            # Successful placements may leave the reported scene unchanged.
            positions[i] = xy
            break
        else:
            break

    raise RuntimeError("Could not place the pudding to the right of the plate")
