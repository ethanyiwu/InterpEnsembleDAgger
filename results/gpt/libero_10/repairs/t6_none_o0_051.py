def program(robot):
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
        positions = tuple(o.pos[:2] for o in items)
        hx, hy = ((plate.size[k] + pudding.size[k]) / 2 for k in (0, 1))

        def beside(p, d, near, far):
            return (abs(p[0] - d[0]) < hx
                    and near <= p[1] - d[1] - hy <= far)

        def clear(i, xy, anchor):
            return all(
                other is items[i] or any(
                    abs(xy[k] - (anchor if other is items[1 - i] else other.pos)[k])
                    >= (items[i].size[k] + other.size[k]) / 2 + 0.002
                    for k in (0, 1))
                for other in objects)

        def placements(i, anchor, near, far):
            x, y = anchor
            sign = 1 - 2 * i
            candidates = [(x + offset * hx, y + sign * (hy + gap))
                          for gap in (0.035, 0.06, 0.015, 0.09, 0.03, 0.005)
                          for offset in (0, -0.4, 0.4, -0.8, 0.8)]
            candidates.extend(grid(x, y + sign * (hy + 0.09)))
            for xy in candidates:
                p, d = (xy, anchor) if i == 0 else (anchor, xy)
                if beside(p, d, near, far) and clear(i, xy, anchor):
                    yield xy

        def moves():
            for near, far in ((0.005, 0.075), (0, 0.14)):
                if beside(*positions, near, far):
                    return
                for i in (1, 0):
                    for xy in placements(i, positions[1 - i], near, far):
                        yield i, xy
                if not beside(*positions, 0, 0.14):
                    for i in (0, 1):
                        for xy in grid(*positions[i]):
                            if (xy != positions[i] and clear(i, xy, positions[1 - i])
                                    and next(placements(1 - i, xy, near, far), None)
                                    is not None):
                                yield i, xy

        failed = set()
        for i, xy in moves():
            key = (*positions, i, xy)
            if key in tried or i in failed:
                continue
            try:
                robot.grasp(items[i])
            except PrimitiveError:
                failed.add(i)
                continue
            tried.add(key)
            robot.place_at(*xy)
            break
        else:
            if beside(*positions, 0, 0.14):
                mug = next(o for o in objects if o.category == "mug"
                           and "white" in o.description.lower())
                robot.grasp(mug)
                robot.place_on(plate)
                return
            break

    raise RuntimeError("Could not place the pudding to the right of the plate")
