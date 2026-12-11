def program(robot):
    def scene():
        objects = robot.objects()
        plate = next(o for o in objects if o.category == "plate")
        mug = next(o for o in objects
                   if o.category == "mug" and "white" in o.description.lower())
        pudding = next(o for o in objects
                       if "chocolate pudding" in o.description.lower())
        return objects, plate, mug, pudding

    def grid(x, y):
        x, y = round(10 * x), round(10 * y)
        return [((x + i) / 10, (y + j) / 10)
                for j in (0, -1, 1) for i in (0, -1, 1)]

    tried = set()
    for aligned in (True, False):
        for _ in range(24):
            objects, plate, mug, pudding = scene()
            items = (plate, pudding)
            p, d = plate.pos[:2], pudding.pos[:2]
            hx, hy = ((plate.size[i] + pudding.size[i]) / 2 for i in (0, 1))

            def beside(a, b):
                gap = a[1] - b[1] - hy
                return abs(a[0] - b[0]) < (min(hx, 0.02) if aligned else hx) and (
                    (0.002 if aligned else 0) <= gap <= 0.04)

            if beside(p, d):
                robot.grasp(mug)
                robot.place_on(plate)
                return

            def clear(item, xy, moved=None, moved_xy=None):
                for other in objects:
                    if other is item:
                        continue
                    pos = moved_xy if other is moved else other.pos
                    if all(abs(xy[i] - pos[i]) <
                           (item.size[i] + other.size[i]) / 2 + 0.002
                           for i in (0, 1)):
                        return False
                return True

            def targets(anchor, sign):
                x, y = anchor
                yield from grid(x, y + sign * (hy + 0.015))
                for gap in (0.015, 0.03, 0.005):
                    for offset in ((0,) if aligned else (0, -0.4, 0.4, -0.8, 0.8)):
                        yield x + offset * hx, y + sign * (hy + gap)

            def plans():
                for first in (1, 0):
                    anchor = items[1 - first].pos[:2]
                    for a in targets(anchor, 1 - 2 * first):
                        pair = (a, anchor) if first == 0 else (anchor, a)
                        if beside(*pair) and clear(items[first], a):
                            yield first, a
                for first in (0, 1):
                    second = 1 - first
                    for a in grid(*items[first].pos[:2]):
                        if not clear(items[first], a):
                            continue
                        for b in targets(a, 1 - 2 * second):
                            pair = (a, b) if first == 0 else (b, a)
                            if beside(*pair) and clear(items[second], b, items[first], a):
                                yield first, a
                                break

            for first, xy in plans():
                key = (first, tuple(round(v, 3) for v in p + d + xy))
                if key in tried:
                    continue
                tried.add(key)
                try:
                    robot.grasp(items[first])
                except PrimitiveError:
                    continue
                robot.place_at(*xy)
                break
            else:
                break

    raise RuntimeError("Could not place the pudding to the right of the plate")
