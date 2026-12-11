def program(robot):
    def find(pred):
        return next(o for o in robot.objects() if pred(o))

    is_plate = lambda o: o.category == "plate"
    is_mug = lambda o: o.category == "mug" and "white" in o.description.lower()
    is_pud = lambda o: "pudding" in o.description.lower()

    def mug_ok():
        p, m = find(is_plate), find(is_mug)
        return (abs(m.pos[0] - p.pos[0]) < p.size[0] / 2 and
                abs(m.pos[1] - p.pos[1]) < p.size[1] / 2 and m.pos[2] > p.pos[2])

    def pud_ok():
        p, d = find(is_plate), find(is_pud)
        return (d.pos[1] < p.pos[1] - p.size[1] / 2 and
                abs(d.pos[0] - p.pos[0]) < p.size[0] / 2 + 0.03 and
                p.pos[1] - d.pos[1] < p.size[1] / 2 + 0.15)

    def mug_target(i):
        if i % 2 == 0:
            return None
        p = find(is_plate)
        return (p.pos[0], p.pos[1])

    def pud_target(i):
        p, d = find(is_plate), find(is_pud)
        half = max(d.size[:2]) / 2
        extra = (0.04, 0.03, 0.05, 0.06, 0.02, 0.07)[i % 6]
        return (p.pos[0], p.pos[1] - (p.size[1] / 2 + half + extra))

    def clamp(v):
        return max(-0.05, min(0.05, v))

    def move(pred, target, ok, tries=6):
        bx = by = 0.0
        for i in range(tries):
            t = None
            try:
                robot.grasp(find(pred))
                t = target(i)
                if t is None:
                    robot.place_on(find(is_plate))
                else:
                    c = (t[0] - bx, t[1] - by)
                    robot.place_at(c[0], c[1])
            except PrimitiveError:
                continue
            if ok():
                return True
            if t is not None:
                o = find(pred)
                bx, by = clamp(o.pos[0] - c[0]), clamp(o.pos[1] - c[1])
        return False

    for _ in range(3):
        if not mug_ok():
            move(is_mug, mug_target, mug_ok)
        if not pud_ok():
            move(is_pud, pud_target, pud_ok)
        if mug_ok() and pud_ok():
            break
