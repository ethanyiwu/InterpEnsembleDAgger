def program(robot):
    def find(pred):
        return next(o for o in robot.objects() if pred(o))

    is_plate = lambda o: o.category == "plate"
    is_mug = lambda o: o.category == "mug" and "white" in o.description.lower()
    is_pud = lambda o: "pudding" in o.description.lower()

    def mug_on_plate():
        p, m = find(is_plate), find(is_mug)
        return (abs(m.pos[0] - p.pos[0]) < p.size[0] / 2 + 0.03 and
                abs(m.pos[1] - p.pos[1]) < p.size[1] / 2 + 0.03 and
                m.pos[2] > p.pos[2] + p.size[2] / 2)

    def edge():
        p = find(is_plate)
        e = p.size[1] / 2
        if mug_on_plate():
            m = find(is_mug)
            e = max(e, p.pos[1] - m.pos[1] + m.size[1] / 2)
        return e

    def pud_right():
        p, d = find(is_plate), find(is_pud)
        off = p.pos[1] - d.pos[1]
        return (abs(d.pos[0] - p.pos[0]) < p.size[0] / 2 + 0.04 and
                p.size[1] / 2 < off < edge() + 0.12)

    def place_mug(i):
        p = find(is_plate)
        if i % 2 == 0:
            robot.place_on(p)
        else:
            robot.place_at(p.pos[0], p.pos[1])

    def place_pud(i):
        p, d = find(is_plate), find(is_pud)
        half = min(d.size[:2]) / 2 if i % 2 == 0 else max(d.size[:2]) / 2
        extra = (0.02, 0.03, 0.015)[i % 3]
        robot.place_at(p.pos[0], p.pos[1] - (edge() + half + extra))

    def move(pred, place, ok, tries=6):
        for i in range(tries):
            if ok():
                return True
            try:
                robot.grasp(find(pred))
                place(i)
            except PrimitiveError:
                continue
        return ok()

    for _ in range(3):
        if not mug_on_plate():
            move(is_mug, place_mug, mug_on_plate)
        if not pud_right():
            move(is_pud, place_pud, pud_right)
        if mug_on_plate() and pud_right():
            break
