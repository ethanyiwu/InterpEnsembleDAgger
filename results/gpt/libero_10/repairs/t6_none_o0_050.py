def program(robot):
    previous = None
    tried = set()

    def grid(x, y):
        x, y = round(10 * x), round(10 * y)
        for dy in (0, -1, 1):
            for dx in (0, -1, 1):
                yield (x + dx) / 10, (y + dy) / 10

    for _ in range(48):
        objects = robot.objects()
        plate = next(o for o in objects if o.category == "plate")
        pudding = next(o for o in objects
                       if "chocolate pudding" in o.description.lower())
        items = plate, pudding
        observed = [o.pos[:2] for o in items]
        if previous is None:
            positions = observed[:]
        else:
            for i in range(2):
                if observed[i] != previous[i]:
                    positions[i] = observed[i]
        previous = observed
        hx, hy = ((plate.size[k] + pudding.size[k]) / 2 for k in (0, 1))

        def beside(p, d, margin):
            return (abs(p[0] - d[0]) < hx
                    and margin <= p[1] - d[1] - hy <= 0.14)

        def clear(i, xy, anchor):
            return all(
                other is items[i] or any(
                    abs(xy[k] - (anchor if other is items[1 - i] else other.pos)[k])
                    >= (items[i].size[k] + other.size[k]) / 2 + 0.002
                    for k in (0, 1))
                for other in objects)

        def placements(i, anchor, margin):
            x, y = anchor
            sign = 1 - 2 * i
            gaps = (0.09, 0.06, 0.035) if margin else (0.015, 0.03, 0.005)
            candidates = list(grid(x, y + sign * (hy + gaps[0])))
            candidates.extend((x + offset * hx, y + sign * (hy + gap))
                              for gap in gaps for offset in (0, -0.4, 0.4, -0.8, 0.8))
            for xy in candidates:
                p, d = (xy, anchor) if i == 0 else (anchor, xy)
                if beside(p, d, margin) and clear(i, xy, anchor):
                    yield xy

        def moves():
            for margin in (0.035, 0):
                if beside(*positions, margin):
                    return
                for i in (1, 0):
                    for xy in placements(i, positions[1 - i], margin):
                        yield i, xy
                for i in (0, 1):
                    for xy in grid(*positions[i]):
                        if (xy != positions[i] and clear(i, xy, positions[1 - i])
                                and next(placements(1 - i, xy, margin), None) is not None):
                            yield i, xy

        failed = set()
        for i, xy in moves():
            key = (*positions, i, xy)
            if key in tried or i in failed:
                continue
            tried.add(key)
            try:
                robot.grasp(items[i])
            except PrimitiveError:
                failed.add(i)
                continue
            robot.place_at(*xy)
            positions[i] = xy
            break
        else:
            if beside(*positions, 0):
                mug = next(o for o in objects
                           if o.category == "mug" and "white" in o.description.lower())
                robot.grasp(mug)
                robot.place_on(plate)
                return
            break

    raise RuntimeError("Could not place the pudding to the right of the plate")
