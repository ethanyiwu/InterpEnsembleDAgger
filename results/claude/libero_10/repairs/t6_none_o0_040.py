def program(robot):
    def find(pred):
        return next((o for o in robot.objects() if pred(o)), None)

    is_plate = lambda o: o.category == "plate"
    is_mug = lambda o: o.category == "mug" and "white" in o.description.lower()
    is_pud = lambda o: "pudding" in o.description.lower()
    stale = [False]

    def plate_xy():
        return tuple(find(is_plate).pos[:2])

    def held(o):
        table = min(x.pos[2] - x.size[2] / 2 for x in robot.objects())
        lifted = o.pos[2] - o.size[2] / 2 > table + 0.04
        return lifted and math.dist(robot.gripper_pos(), o.pos) < max(o.size) + 0.05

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
        d, p = find(is_pud), find(is_plate)
        gap = (p.pos[1] - p.size[1] / 2) - d.pos[1]
        return (gap > 0 and gap < 0.09 and
                abs(d.pos[0] - p.pos[0]) < p.size[0] / 2 and not held(d))

    def try_grasp(o):
        try:
            robot.grasp(o)
            return True
        except PrimitiveError:
            return False

    def pud_target(i):
        p, m, d = find(is_plate), find(is_mug), find(is_pud)
        px, py = plate_xy()
        half_d = (d.size[0] + d.size[1]) / 4
        edge = py - p.size[1] / 2
        if not stale[0] and mug_ok():
            edge = min(edge, m.pos[1] - max(m.size[0], m.size[1]) / 2)
        margin = [0.035, 0.045, 0.025, 0.05][i % 4]
        dx = [0.0, -0.015, 0.015, -0.025][i % 4]
        return px + dx, edge - half_d - margin

    def free_spot(skip):
        px, py = plate_xy()
        avoid = [o.pos[:2] for o in robot.objects() if o.description != skip]
        avoid += [(px, py - 0.12), (px, py - 0.18)]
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

    def place_mug(i):
        if i % 2 == 0:
            robot.place_on(find(is_plate))
        else:
            robot.place_at(*plate_xy())

    def attempt(pred, place, ok, tries=6):
        for i in range(tries):
            if not stale[0] and ok():
                return True
            h = holding()
            if h is not None and not pred(h):
                put_away()
            o = find(pred)
            before = tuple(o.pos)
            if not held(o) and not try_grasp(o):
                continue
            try:
                place(i)
                placed = True
            except PrimitiveError:
                placed = False
            if placed and tuple(find(pred).pos) == before:
                stale[0] = True
                return True
            if stale[0] or ok():
                return True
        return False

    mug_done = False
    rounds = 4
    for k in range(rounds):
        if not stale[0]:
            mug_done = mug_ok()
        if not mug_done:
            mug_done = attempt(is_mug, place_mug, mug_ok, 10)
        if not mug_done and k < rounds - 1:
            continue
        pud_done = attempt(is_pud, lambda i: robot.place_at(*pud_target(i)), pud_ok)
        if stale[0] and mug_done and pud_done:
            break
        if not stale[0] and mug_ok() and pud_ok():
            break
    put_away()
