def program(robot):
    def find(pred):
        return next((o for o in robot.objects() if pred(o)), None)

    is_plate = lambda o: o.category == "plate"
    is_mug = lambda o: o.category == "mug" and "white" in o.description.lower()
    is_pudding = lambda o: "pudding" in o.description.lower()
    is_task = lambda o: is_plate(o) or is_mug(o) or is_pudding(o)
    stale = [False]
    plate_at = [None]
    cleared = set()

    def plate_xy():
        return plate_at[0] if plate_at[0] is not None else tuple(find(is_plate).pos[:2])

    def held(o):
        table = min(x.pos[2] - x.size[2] / 2 for x in robot.objects())
        g = robot.gripper_pos()
        lifted = o.pos[2] - o.size[2] / 2 > table + 0.04
        return lifted and math.dist(g, o.pos) < max(o.size) + 0.05

    def holding():
        return next((o for o in robot.objects() if held(o)), None)

    def mug_ok():
        m, p = find(is_mug), find(is_plate)
        p_bot = p.pos[2] - p.size[2] / 2
        return (abs(m.pos[0] - p.pos[0]) < max(p.size[0], m.size[0]) / 2 + 0.02 and
                abs(m.pos[1] - p.pos[1]) < max(p.size[1], m.size[1]) / 2 + 0.02 and
                m.pos[2] - m.size[2] / 2 > p_bot + max(0.005, 0.3 * p.size[2]) and
                not held(m))

    def pud_ok():
        d, p = find(is_pudding), find(is_plate)
        return (d.pos[1] < p.pos[1] - p.size[1] / 2 and
                abs(d.pos[0] - p.pos[0]) < p.size[0] / 2 + 0.08 and
                p.pos[1] - d.pos[1] < 0.3 and not held(d))

    def try_grasp(o):
        try:
            robot.grasp(o)
        except PrimitiveError:
            return False
        return True

    def pud_target(i):
        p, m, d = find(is_plate), find(is_mug), find(is_pudding)
        px, py = plate_xy()
        half_d = max(d.size[0], d.size[1]) / 2
        edge = py - p.size[1] / 2
        if not stale[0] and mug_ok():
            edge = min(edge, m.pos[1] - max(m.size[0], m.size[1]) / 2)
        margin = [0.04, 0.06, 0.03, 0.08][i % 4]
        dx = [0.0, -0.02, 0.02, -0.04][i % 4]
        x = min(px + dx, 0.1)
        y = max(edge - half_d - margin, py - 0.25)
        return x, y

    def free_spot(skip):
        avoid = [o.pos[:2] for o in robot.objects() if o.description != skip]
        avoid += [pud_target(0)]
        cands = [(cx, cy) for cx in [-0.2, -0.1, 0.0, 0.1]
                 for cy in [-0.25, -0.15, -0.05, 0.05, 0.15, 0.25]]
        return max(cands, key=lambda c: min(math.dist(c, a) for a in avoid))

    def put_away():
        h = holding()
        if h is not None:
            try:
                robot.place_at(*free_spot(h.description))
            except PrimitiveError:
                pass

    def clear_distractors():
        for x in robot.objects():
            if is_task(x) or x.description in cleared:
                continue
            cleared.add(x.description)
            if try_grasp(x):
                try:
                    robot.place_at(*free_spot(x.description))
                except PrimitiveError:
                    pass

    def move_plate():
        p0 = tuple(find(is_plate).pos)
        others = [o.pos[:2] for o in robot.objects() if not is_plate(o)]
        score = lambda c: min(min(math.dist(c, a), math.dist((c[0], c[1] - 0.17), a) + 0.03)
                              for a in others)
        cands = [(cx, cy) for cx in [-0.1, -0.05, 0.0, 0.05]
                 for cy in [-0.05, 0.0, 0.05, 0.1, 0.15]]
        for c in sorted(cands, key=score, reverse=True)[:4]:
            placed = False
            if try_grasp(find(is_plate)):
                try:
                    robot.place_at(*c)
                    placed = True
                except PrimitiveError:
                    pass
            put_away()
            if math.dist(find(is_plate).pos[:2], p0[:2]) > 0.05:
                return
            if placed:
                plate_at[0] = c
                stale[0] = True
                return

    def place_mug(i):
        if i % 2 == 0:
            robot.place_on(find(is_plate))
        else:
            robot.place_at(*plate_xy())

    def do(pred, place, ok):
        for i in range(8):
            h = holding()
            if h is not None and not pred(h):
                put_away()
            o = find(pred)
            before = None
            if not held(o):
                if i >= 2:
                    clear_distractors()
                    o = find(pred)
                before = tuple(o.pos)
                if not try_grasp(o):
                    continue
            try:
                place(i)
            except PrimitiveError:
                pass
            n = find(pred)
            if before is not None and tuple(n.pos) == before:
                stale[0] = True
            if stale[0] or ok():
                return True
        return False

    if find(is_plate).pos[0] > 0.12 and not mug_ok():
        move_plate()
    for k in range(3):
        if not mug_ok():
            do(is_mug, place_mug, mug_ok)
        if not pud_ok():
            do(is_pudding, lambda i: robot.place_at(*pud_target(i)), pud_ok)
        if stale[0] or (mug_ok() and pud_ok()):
            break
    put_away()
