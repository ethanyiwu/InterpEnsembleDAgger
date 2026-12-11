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

    pud0 = find(is_pud)
    half0 = max(pud0.size[0], pud0.size[1]) / 2

    def pud_ok():
        p, d = find(is_plate), find(is_pud)
        gap = p.pos[1] - d.pos[1]
        return (p.size[1] / 2 < gap < p.size[1] / 2 + half0 + 0.08 and
                abs(d.pos[0] - p.pos[0]) < p.size[0] / 2 + 0.02 and
                abs(d.pos[2] - p.pos[2]) < 0.05)

    def pud_target():
        p = find(is_plate)
        return p.pos[0], p.pos[1] - (p.size[1] / 2 + half0 + 0.02)

    def clamp(v, lim=0.03):
        return max(-lim, min(lim, v))

    def release():
        g = robot.gripper_pos()
        try:
            robot.place_at(g[0], g[1])
        except PrimitiveError:
            pass

    def free_spot(skip):
        others = [o for o in robot.objects() if o.description != skip]
        tx, ty = pud_target()
        cands = [(x / 100.0, y / 100.0) for x in range(-25, 26, 5) for y in range(-30, 31, 5)]
        def clearance(c):
            d = [math.hypot(c[0] - o.pos[0], c[1] - o.pos[1]) - max(o.size[0], o.size[1]) / 2
                 for o in others]
            d.append(math.hypot(c[0] - tx, c[1] - ty) - half0 - 0.03)
            return min(d)
        return max(cands, key=clearance)

    moved = set()

    def clear_near(pred):
        t = find(pred)
        others = [o for o in robot.objects() if not is_key(o) and o.description not in moved]
        if not others:
            return
        o = min(others, key=lambda o: math.hypot(o.pos[0] - t.pos[0], o.pos[1] - t.pos[1]))
        moved.add(o.description)
        try:
            robot.grasp(o)
            robot.place_at(*free_spot(o.description))
        except PrimitiveError:
            release()

    def attempt(pred, ok, target=None, tries=4):
        cx = cy = 0.0
        fails = 0
        for _ in range(tries):
            if ok():
                return True
            o0 = find(pred).pos
            try:
                robot.grasp(find(pred))
                if target is None:
                    robot.place_on(find(is_plate))
                else:
                    tx, ty = target()
                    robot.place_at(tx + cx, ty + cy)
            except PrimitiveError:
                release()
                fails += 1
                clear_near(pred)
                continue
            o = find(pred).pos
            if max(abs(a - b) for a, b in zip(o, o0)) < 1e-4:
                release()
                fails += 1
                clear_near(pred)
                continue
            if target is not None:
                cx = clamp(cx + tx - o[0])
                cy = clamp(cy + ty - o[1])
        return ok()

    release()
    for i in range(3):
        if i % 2 == 0:
            attempt(is_mug, mug_ok)
            attempt(is_pud, pud_ok, pud_target)
        else:
            attempt(is_pud, pud_ok, pud_target)
            attempt(is_mug, mug_ok)
        if mug_ok() and pud_ok():
            break
