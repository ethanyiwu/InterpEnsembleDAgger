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

    def pud_right():
        p, d = find(is_plate), find(is_pud)
        off = p.pos[1] - d.pos[1]
        return (abs(d.pos[0] - p.pos[0]) < p.size[0] / 2 + 0.05 and
                p.size[1] / 2 < off < p.size[1] / 2 + 0.2)

    p0, m0, d0 = find(is_plate), find(is_mug), find(is_pud)
    edge = max(p0.size[1], max(m0.size[:2])) / 2
    pud_half = max(d0.size[:2]) / 2

    def place_mug(i):
        robot.place_on(find(is_plate))

    def place_pud(i):
        p = find(is_plate)
        extra = (0.035, 0.05, 0.025)[i % 3]
        robot.place_at(p.pos[0], p.pos[1] - (edge + pud_half + extra))

    def move(pred, place, ok, tries=4):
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
        move(is_mug, place_mug, mug_on_plate)
        move(is_pud, place_pud, pud_right)
        if mug_on_plate() and pud_right():
            break
