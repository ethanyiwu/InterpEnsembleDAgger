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

    def place_mug(i):
        robot.place_on(find(is_plate))

    def place_pud(i):
        p, d = find(is_plate), find(is_pud)
        half = max(d.size[:2]) / 2
        extra = (0.03, 0.04, 0.02, 0.05)[i % 4]
        dx = (0.0, 0.01, -0.01, 0.0)[i % 4]
        robot.place_at(p.pos[0] + dx, p.pos[1] - (p.size[1] / 2 + half + extra))

    def move(pred, place, ok, tries=6):
        for i in range(tries):
            try:
                robot.grasp(find(pred))
                place(i)
            except PrimitiveError:
                continue
            if ok():
                return True
        return False

    for _ in range(3):
        if not mug_ok():
            move(is_mug, place_mug, mug_ok)
        if not pud_ok():
            move(is_pud, place_pud, pud_ok)
        if mug_ok() and pud_ok():
            break
