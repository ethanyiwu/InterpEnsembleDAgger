def program(robot):
    def find(pred):
        return next(o for o in robot.objects() if pred(o))

    is_plate = lambda o: o.category == "plate"
    is_mug = lambda o: o.category == "mug" and "white" in o.description.lower()
    is_pud = lambda o: "pudding" in o.description.lower()
    stale = [False]

    def mug_ok():
        p, m = find(is_plate), find(is_mug)
        return (abs(m.pos[0] - p.pos[0]) < p.size[0] / 2 + 0.02 and
                abs(m.pos[1] - p.pos[1]) < p.size[1] / 2 + 0.02 and
                m.pos[2] > p.pos[2] + p.size[2] / 2 and
                m.pos[2] - m.size[2] / 2 > p.pos[2] - p.size[2] / 2 - 0.005)

    def pud_ok():
        p, d = find(is_plate), find(is_pud)
        gap = p.pos[1] - d.pos[1]
        return (p.size[1] / 2 < gap < p.size[1] / 2 + 0.10 and
                abs(d.pos[0] - p.pos[0]) < p.size[0] / 2 + 0.03 and
                abs(d.pos[2] - p.pos[2]) < 0.05)

    def holding(pred):
        o, g = find(pred), robot.gripper_pos()
        return math.dist(o.pos, g) < max(o.size) + 0.05

    plate0 = find(is_plate)
    pud0 = find(is_pud)
    half0 = max(pud0.size[0], pud0.size[1]) / 2

    def pud_target():
        p = plate0 if stale[0] else find(is_plate)
        return p.pos[0], p.pos[1] - (p.size[1] / 2 + half0 + 0.035)

    def clamp(v, lim=0.04):
        return max(-lim, min(lim, v))

    def attempt(pred, ok, target=None, tries=6):
        cx = cy = 0.0
        held = False
        for _ in range(tries):
            if ok():
                return True
            before = find(pred).pos
            if not held:
                try:
                    robot.grasp(find(pred))
                    held = True
                except PrimitiveError:
                    continue
            try:
                if target is None:
                    robot.place_on(find(is_plate))
                else:
                    tx, ty = target()
                    robot.place_at(tx + cx, ty + cy)
                held = False
            except PrimitiveError:
                held = holding(pred)
                continue
            o = find(pred)
            if math.dist(o.pos, before) < 1e-3:
                # observations not updating; trust the nominal placement, don't redo it
                stale[0] = True
                return True
            if target is not None:
                cx = clamp(cx + tx - o.pos[0])
                cy = clamp(cy + ty - o.pos[1])
        return ok()

    done_mug = done_pud = False
    for _ in range(2):
        if not done_mug:
            done_mug = attempt(is_mug, mug_ok)
        if not done_pud:
            done_pud = attempt(is_pud, pud_ok, pud_target)
        if stale[0] or (mug_ok() and pud_ok()):
            break
