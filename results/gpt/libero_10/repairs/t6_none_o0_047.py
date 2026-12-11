def program(robot):
    objects = robot.objects()
    plate = next(o for o in objects if o.category == "plate")
    mug = next(o for o in objects
               if o.category == "mug" and "white" in o.description.lower())
    pudding = next(o for o in objects
                   if "chocolate pudding" in o.description.lower())

    half_x = (plate.size[0] + pudding.size[0]) / 2
    half_y = (plate.size[1] + pudding.size[1]) / 2
    plate_xy, pudding_xy = plate.pos[:2], pudding.pos[:2]

    def beside(p, d):
        gap = p[1] - d[1] - half_y
        return abs(p[0] - d[0]) < half_x and 0 <= gap <= 0.04

    def grid(xy):
        x, y = (round(v * 10) for v in xy)
        return [((x + i) / 10, (y + j) / 10)
                for j in (0, -1, 1) for i in (0, -1, 1)]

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

    def plans():
        if beside(plate_xy, pudding_xy):
            yield []
            return

        for exact in (False, True):
            for item, anchor, direction in (
                    (pudding, plate_xy, -1), (plate, pudding_xy, 1)):
                targets = [(anchor[0] + offset * half_x,
                            anchor[1] + direction * (half_y + gap))
                           for gap in (0.02, 0.035, 0.005)
                           for offset in (0, -0.4, 0.4, -0.8, 0.8)]
                candidates = targets if exact else grid(targets[0])
                for xy in candidates:
                    p, d = (plate_xy, xy) if item is pudding else (xy, pudding_xy)
                    if beside(p, d) and clear(item, xy):
                        yield [(item, xy)]

            if not exact:
                for first, second, direction in (
                        (plate, pudding, -1), (pudding, plate, 1)):
                    for a in grid(first.pos[:2]):
                        if not clear(first, a):
                            continue
                        for b in grid((a[0], a[1] + direction * (half_y + 0.02))):
                            p, d = (a, b) if first is plate else (b, a)
                            if beside(p, d) and clear(second, b, first, a):
                                yield [(first, a), (second, b)]

    def locate(item, xy):
        return min((o for o in robot.objects()
                    if (o.category, o.description) == (item.category, item.description)),
                   key=lambda o: math.dist(o.pos[:2], xy))

    for plan in plans():
        if plan:
            first, xy = plan[0]
            try:
                robot.grasp(first)
            except PrimitiveError:
                continue
            robot.place_at(*xy)
            if len(plan) == 2:
                second, target = plan[1]
                robot.grasp(locate(second, second.pos[:2]))
                robot.place_at(*target)

        target = next((xy for item, xy in plan if item is plate), plate_xy)
        destination = locate(plate, target)
        robot.grasp(locate(mug, mug.pos[:2]))
        robot.place_on(destination)
        return

    raise RuntimeError("Could not place the pudding to the right of the plate")
