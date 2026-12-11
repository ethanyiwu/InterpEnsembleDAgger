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
        return (gap > p.size[1] / 2 and gap < p.size[1] / 2 + 0.10 and
                abs(d.pos[0] - p.pos[0]) < p.size[0] / 2 + 0.03)

    def pud_target(i):
        p, d = find(is_plate), find(is_pud)
        half = d.size[1] / 2
        extra = (0.02, 0.01, 0.03, 0.015, 0.025, 0.005)[i % 6]
        return (p.pos[0], p.pos[1] - (p.size[1] / 2 + half + extra))

    def clamp(v):
        return max(-0.03, min(0.03, v))

    def place_mug(tries=6):
        for _ in range(tries):
            try:
                robot.grasp(find(is_mug))
                robot.place_on(find(is_plate))
            except PrimitiveError:
                continue
            if mug_ok():
                return True
        return False

    def place_pud(tries=6):
        bx = by = 0.0
        for i in range(tries):
            t = pud_target(i)
            c = (t[0] - bx, t[1] - by)
            try:
                robot.grasp(find(is_pud))
                robot.place_at(c[0], c[1])
            except PrimitiveError:
                continue
            if pud_ok():
                return True
            o = find(is_pud)
            bx, by = clamp(o.pos[0] - c[0]), clamp(o.pos[1] - c[1])
        return False

    for _ in range(3):
        if not mug_ok():
            place_mug()
        if not pud_ok():
            place_pud()
        if mug_ok() and pud_ok():
            break
