def program(robot):
    def find(pred):
        return next(o for o in robot.objects() if pred(o))

    is_plate = lambda o: o.category == "plate"
    is_mug = lambda o: o.category == "mug" and "white" in o.description.lower()
    is_pud = lambda o: "pudding" in o.description.lower()
    is_key = lambda o: is_plate(o) or is_mug(o) or is_pud(o)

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

    def free_spot(skip):
        others = [o for o in robot.objects() if o.description != skip]
        tx, ty = pud_target()
        cands = [(x / 100.0, y / 100.0) for x in range(-25, 26, 5) for y in range(-30, 31, 5)]
        def clearance(c):
            d = [math.hypot(c[0] - o.pos[0], c[1] - o.pos[1]) - max(o.size[0], o.size[1]) / 2
                 for o in others]
            d.append(math.hypot(c[0] - tx, c[1] - ty) - half0)
            return min(d)
        return max(cands, key=clearance)

    cleared = set()

    def clear_near(pred):
        t = find(pred)
        others = [o for o in robot.objects()
                  if not is_key(o) and o.description not in cleared]
        if not others:
            return False
        o = min(others, key=lambda o: math.hypot(o.pos[0] - t.pos[0], o.pos[1] - t.pos[1]))
        cleared.add(o.description)
        try:
            robot.grasp(o)
            robot.place_at(*free_spot(o.description))
        except PrimitiveError:
            pass
        return True

    def attempt(pred, ok, target=None, tries=10):
        cx = cy = 0.0
        n = fails = 0
        for i in range(tries):
            if ok():
                return True
            o0 = find(pred).pos
            try:
                robot.grasp(find(pred))
            except PrimitiveError:
                fails += 1
                if fails >= 2:
                    clear_near(pred)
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
                fails += 1
                if fails >= 2:
                    clear_near(pred)
                continue
            if target is not None:
                cx = clamp(cx + tx - o[0])
                cy = clamp(cy + ty - o[1])
        return ok()

    for _ in range(4):
        attempt(is_mug, mug_ok)
        attempt(is_pud, pud_ok, pud_target)
        if mug_ok() and pud_ok():
            break
