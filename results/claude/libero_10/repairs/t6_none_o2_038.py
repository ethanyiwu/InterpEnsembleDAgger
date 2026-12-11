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

    def pud_target():
        p, d = find(is_plate), find(is_pud)
        half = max(d.size[0], d.size[1]) / 2
        return p.pos[0], p.pos[1] - (p.size[1] / 2 + half + 0.035)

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
                # observations not updating; trust the nominal placement
                return ok()
            if target is not None:
                cx = clamp(cx + tx - o.pos[0])
                cy = clamp(cy + ty - o.pos[1])
        return ok()

    for _ in range(2):
        attempt(is_mug, mug_ok)
        attempt(is_pud, pud_ok, pud_target)
        if mug_ok() and pud_ok():
            break
