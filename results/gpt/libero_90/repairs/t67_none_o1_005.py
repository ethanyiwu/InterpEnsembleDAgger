def program(robot):
    tried = set()
    for attempt in range(7):
        objects = robot.objects()
        mug = next(o for o in objects if o.category == "mug"
                   and o.description.strip().lower() == "white mug")
        plate = max((o for o in objects if o.category == "plate"),
                    key=lambda o: o.pos[1])

        if (mug.pos[2] - mug.size[2] / 2 > plate.pos[2] - plate.size[2] / 2 + .002
                and all(abs(mug.pos[i] - plate.pos[i]) <= plate.size[i] / 2
                        for i in (0, 1))):
            return
        if attempt == 6:
            raise RuntimeError("The white mug did not reach the left plate")

        staging = None
        if attempt in (2, 4):
            obstacles = [o for o in objects if o is not mug] + robot.fixtures()
            blockers = [o for o in obstacles if o is not plate]

            def clearance(point, nearby):
                return min((max(abs(point[i] - o.pos[i])
                                - (mug.size[i] + o.size[i]) / 2 for i in (0, 1))
                            for o in nearby), default=1.0)

            def route_clearance(point):
                return min(clearance(tuple(a + (b - a) * k / 20
                                           for a, b in zip(start, end)), blockers)
                           for start, end in ((mug.pos, point), (point, plate.pos))
                           for k in range(21))

            xs, ys = zip(*(o.pos[:2] for o in objects))
            spots = ((x / 10, y / 10)
                     for x in range(round(10 * min(xs)), round(10 * max(xs)) + 1)
                     for y in range(round(10 * min(ys)), round(10 * max(ys)) + 1))
            staging = max((p for p in spots if p not in tried
                           and clearance(p, obstacles) > .005
                           and math.hypot(p[0] - mug.pos[0], p[1] - mug.pos[1]) > .04),
                          key=route_clearance, default=None)

        try:
            robot.grasp(mug)
        except PrimitiveError:
            continue
        if staging is None:
            robot.place_on(plate)
        else:
            tried.add(staging)
            robot.place_at(*staging)
