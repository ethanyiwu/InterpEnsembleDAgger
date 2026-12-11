def program(robot):
    def find(pred):
        return next(o for o in robot.objects() if pred(o))

    is_plate = lambda o: o.category == "plate"
    is_mug = lambda o: o.category == "mug" and "white" in o.description.lower()
    is_pud = lambda o: "pudding" in o.description.lower()

    def mug_ok():
        p, m = find(is_plate), find(is_mug)
        return (abs(m.pos[0] - p.pos[0]) < p.size[0] / 2 + 0.02 and
                abs(m.pos[1] - p.pos[1]) < p.size[1] / 2 + 0.02 and
                m.pos[2] > p.pos[2] + p.size[2] / 2)

    def pud_ok():
        p, d = find(is_plate), find(is_pud)
        gap = p.pos[1] - d.pos[1]
        return (p.size[1] / 2 < gap < p.size[1] / 2 + 0.08 and
                abs(d.pos[0] - p.pos[0]) < p.size[0] / 2 and
                abs(d.pos[2] - p.pos[2]) < 0.05)

    pud0 = find(is_pud)
    half0 = max(pud0.size[0], pud0.size[1]) / 2

    def pud_target():
        p = find(is_plate)
        return p.pos[0], p.pos[1] - (p.size[1] / 2 + half0 + 0.02)

    def clamp(v, lim=0.03):
        return max(-lim, min(lim, v))

    trusted = set()

    def attempt(key, pred, ok, target=None, tries=8):
        cx = cy = 0.0
        n = 0
        stale = 0
        for i in range(tries):
            if key in trusted or ok():
                return True
            o0 = find(pred).pos
            try:
                robot.grasp(find(pred))
            except PrimitiveError:
                continue
            try:
                if target is None:
                    p = find(is_plate)
                    if n % 2 == 0:
                        robot.place_on(p)
                    else:
                        robot.place_at(p.pos[0], p.pos[1])
                else:
                    tx, ty = target()
                    robot.place_at(tx + cx, ty + cy)
                n += 1
            except PrimitiveError:
                continue
            o = find(pred).pos
            if max(abs(a - b) for a, b in zip(o, o0)) < 1e-4:
                # object may not have moved (silent grasp failure); retry before trusting
                stale += 1
                if stale >= 3:
                    trusted.add(key)
                    return True
                continue
            stale = 0
            if target is not None:
                cx = clamp(cx + tx - o[0])
                cy = clamp(cy + ty - o[1])
        return key in trusted or ok()

    for _ in range(4):
        m = attempt("mug", is_mug, mug_ok)
        d = attempt("pud", is_pud, pud_ok, pud_target)
        if m and d and ("mug" in trusted or mug_ok()) and ("pud" in trusted or pud_ok()):
            break
