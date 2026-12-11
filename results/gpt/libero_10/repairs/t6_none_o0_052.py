def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    pudding = next(o for o in objects
                   if "chocolate pudding" in o.description.lower())
    mug = next(o for o in objects if o.category == "mug"
               and "white" in o.description.lower())
    items = plate, pudding
    positions = plate.pos[:2], pudding.pos[:2]
    hx, hy = ((plate.size[k] + pudding.size[k]) / 2 for k in (0, 1))

    def beside(p, d):
        return abs(p[0] - d[0]) < hx and 0 <= p[1] - d[1] - hy <= 0.14

    def clear(i, xy, anchor):
        return all(
            other is items[i] or any(
                abs(xy[k] - (anchor if other is items[1 - i] else other.pos)[k])
                >= (items[i].size[k] + other.size[k]) / 2 + 0.002
                for k in (0, 1))
            for other in objects
        )

    def grid(x, y):
        x, y = round(10 * x), round(10 * y)
        for dy in (0, -1, 1):
            for dx in (0, -1, 1):
                yield (x + dx) / 10, (y + dy) / 10

    def destination(i, anchor):
        x, y = anchor
        sign = 1 - 2 * i
        candidates = list(grid(x, y + sign * (hy + 0.06)))
        candidates.extend(
            (x + offset * hx, y + sign * (hy + gap))
            for gap in (0.035, 0.06, 0.015, 0.09, 0.03, 0.005)
            for offset in (0, -0.4, 0.4, -0.8, 0.8)
        )
        for xy in candidates:
            p, d = (xy, anchor) if i == 0 else (anchor, xy)
            if beside(p, d) and clear(i, xy, anchor):
                return xy

    def plans():
        if beside(*positions):
            yield ()
            return
        for i in (1, 0):
            xy = destination(i, positions[1 - i])
            if xy is not None:
                yield ((i, xy),)
        for i in (0, 1):
            for xy in grid(*positions[i]):
                if xy != positions[i] and clear(i, xy, positions[1 - i]):
                    target = destination(1 - i, xy)
                    if target is not None:
                        yield ((i, xy), (1 - i, target))

    failed = set()
    for plan in plans():
        if any(i in failed for i, _ in plan):
            continue
        if plan:
            i, xy = plan[0]
            try:
                robot.grasp(items[i])
            except PrimitiveError:
                failed.add(i)
                continue
            robot.place_at(*xy)
            for i, xy in plan[1:]:
                robot.grasp(items[i])
                robot.place_at(*xy)
        robot.grasp(mug)
        robot.place_on(next(o for o in robot.objects() if o.category == "plate"))
        return

    raise RuntimeError("Could not place the pudding to the right of the plate")
