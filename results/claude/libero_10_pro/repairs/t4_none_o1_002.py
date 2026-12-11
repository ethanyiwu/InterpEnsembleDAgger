def program(robot):
    objs = robot.objects()
    plates = sorted([o for o in objs if o.category == "plate"], key=lambda o: o.pos[1])
    right_plate, left_plate = plates[0], plates[-1]

    def find(desc):
        return next(o for o in robot.objects() if o.description == desc)

    def seg_dist(p, a, b):
        ax, ay = a[0], a[1]
        dx, dy = b[0] - ax, b[1] - ay
        L = dx * dx + dy * dy
        t = 0.0 if L == 0 else max(0.0, min(1.0, ((p[0] - ax) * dx + (p[1] - ay) * dy) / L))
        return math.hypot(p[0] - (ax + t * dx), p[1] - (ay + t * dy))

    def clearance(a, b, desc):
        d = [seg_dist(o.pos, a, b) for o in robot.objects()
             if o.description != desc and o.category != "plate"]
        return min(d) if d else 1.0

    def spot_clear(w, desc):
        d = [seg_dist(o.pos, w, w) for o in robot.objects() if o.description != desc]
        return min(d) if d else 1.0

    def grab(desc):
        for _ in range(3):
            try:
                robot.grasp(find(desc))
                return
            except PrimitiveError:
                continue
        raise PrimitiveError("grasp failed: " + desc)

    def move(desc, target):
        a, t = find(desc).pos, target.pos
        direct = clearance(a, t, desc)
        if direct < 0.08:
            mx, my = (a[0] + t[0]) / 2, (a[1] + t[1]) / 2
            best, best_w = direct, None
            for r in (0.12, 0.18, 0.25):
                for k in range(16):
                    ang = 2 * math.pi * k / 16
                    w = (mx + r * math.cos(ang), my + r * math.sin(ang))
                    if not (-0.3 <= w[0] <= 0.15 and -0.35 <= w[1] <= 0.35):
                        continue
                    s = min(clearance(a, w, desc), clearance(w, t, desc), spot_clear(w, desc))
                    if s > best:
                        best, best_w = s, w
            if best_w is not None:
                grab(desc)
                robot.place_at(best_w[0], best_w[1])
        grab(desc)
        robot.place_on(target)

    tasks = [("white mug", left_plate), ("yellow and white mug", right_plate)]
    m0, m1 = find(tasks[0][0]), find(tasks[1][0])
    # Do first the move whose carry path stays clear of the other mug.
    if seg_dist(m1.pos, m0.pos, tasks[0][1].pos) < seg_dist(m0.pos, m1.pos, tasks[1][1].pos):
        tasks.reverse()
    for desc, target in tasks:
        move(desc, target)
