def program(robot):
    tried = []

    def distance(a, b):
        return math.hypot(a[0] - b[0], a[1] - b[1])

    for attempt in range(13):
        objects = robot.objects()
        mug = next(o for o in objects if o.category == "mug"
                   and o.description.strip().lower() == "white mug")
        plate = max((o for o in objects if o.category == "plate"),
                    key=lambda o: o.pos[1])
        start, goal = mug.pos[:2], plate.pos[:2]
        if (mug.pos[2] - mug.size[2] / 2 > plate.pos[2] - plate.size[2] / 2 + .002
                and all(abs(start[i] - goal[i]) <= plate.size[i] / 2
                        for i in (0, 1))):
            return
        if attempt == 12:
            break

        def unused(stop):
            return not any(
                distance(start, origin) < .008
                and (stop is previous or (stop is not None and previous is not None
                                          and distance(stop, previous) < .008))
                for origin, previous in tried
            )

        staging = None
        if tried:
            obstacles = []
            for obj in objects + robot.fixtures():
                if obj is mug:
                    continue
                half = [(obj.size[i] + mug.size[i]) / 2 + .005 for i in (0, 1)]
                box = [(obj.pos[i] - half[i], obj.pos[i] + half[i]) for i in (0, 1)]
                obstacles.append((obj, box))

            def clear(a, b, destination=None):
                return all(obj is destination or any(
                    max(a[i], b[i]) < lo or min(a[i], b[i]) > hi
                    for i, (lo, hi) in enumerate(box))
                    for obj, box in obstacles)

            if not unused(None) or not clear(start, goal, plate):
                routes = []
                for axis in (0, 1):
                    lanes = {start[axis], goal[axis]}
                    for _, box in obstacles:
                        lo, hi = box[axis]
                        for gap in (.01, .025):
                            lanes.update((lo - gap, hi + gap))
                    for lane in lanes:
                        a, b = list(start), list(goal)
                        a[axis] = b[axis] = lane
                        stops = list(dict.fromkeys((start, tuple(a), tuple(b), goal)))
                        if len(stops) < 3 or not unused(stops[1]):
                            continue
                        legs = list(zip(stops, stops[1:]))
                        if all(clear(p, q, plate if q == goal else None) for p, q in legs):
                            routes.append((sum(distance(p, q) for p, q in legs),
                                           len(stops), stops[1]))
                if routes:
                    staging = min(routes)[2]
                elif not unused(None):
                    break

        try:
            robot.grasp(mug)
        except PrimitiveError:
            continue
        tried.append((start, staging))
        if staging is None:
            robot.place_on(plate)
        else:
            robot.place_at(*staging)

    raise RuntimeError("The white mug did not reach the left plate")
