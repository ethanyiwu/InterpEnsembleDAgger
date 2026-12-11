def program(robot):
    def find(pred):
        return next(o for o in robot.objects() if pred(o))

    is_plate = lambda o: o.category == "plate"
    is_mug = lambda o: o.category == "mug" and "white" in o.description.lower()
    is_pud = lambda o: "pudding" in o.description.lower()

    def mug_ok():
        p, m = find(is_plate), find(is_mug)
        return (abs(m.pos[0] - p.pos[0]) < p.size[0] / 2 + 0.02 and
                abs(m.pos[1] - p.pos[1]) < p.size[1] / 2 + 0.02 and m.pos[2] > p.pos[2])

    def pud_ok():
        p, d = find(is_plate), find(is_pud)
        gap = p.pos[1] - d.pos[1]
        return (p.size[1] / 2 < gap < p.size[1] / 2 + 0.10 and
                abs(d.pos[0] - p.pos[0]) < p.size[0] / 2 + 0.03 and
                abs(d.pos[2] - p.pos[2]) < 0.05)

    def clamp(v):
        return max(-0.03, min(0.03, v))

    def same(a, b):
        return max(abs(x - y) for x, y in zip(a, b)) < 1e-3

    def attempt(pred, ok, place, tries=3):
        last = None
        for i in range(tries):
            if ok():
                return True
            o = find(pred)
            if last is not None and same(o.pos, last):
                return False
            last = o.pos
            try:
                robot.grasp(o)
                place(i)
            except PrimitiveError:
                last = None
        return ok()

    def place_mug(i):
        robot.place_on(find(is_plate))

    err = [0.0, 0.0]

    def place_pud(i):
        p, d = find(is_plate), find(is_pud)
        half = max(d.size[0], d.size[1]) / 2
        extra = (0.02, 0.01, 0.03)[i % 3]
        tx = p.pos[0]
        ty = p.pos[1] - (p.size[1] / 2 + half + extra)
        cx, cy = tx - err[0], ty - err[1]
        robot.place_at(cx, cy)
        o = find(is_pud)
        err[0], err[1] = clamp(o.pos[0] - cx), clamp(o.pos[1] - cy)

    for _ in range(3):
        attempt(is_mug, mug_ok, place_mug)
        attempt(is_pud, pud_ok, place_pud)
        if mug_ok() and pud_ok():
            break
