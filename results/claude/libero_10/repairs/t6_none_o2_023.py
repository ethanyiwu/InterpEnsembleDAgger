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
        return (abs(d.pos[0] - p.pos[0]) < p.size[0] / 2 + 0.04 and
                p.size[1] / 2 < off < p.size[1] / 2 + 0.15)

    def place_mug(i):
        p = find(is_plate)
        if i % 2 == 0:
            robot.place_on(p)
        else:
            dx = (0.0, 0.01, -0.01, 0.0)[(i // 2) % 4]
            robot.place_at(p.pos[0] + dx, p.pos[1])

    def place_pud(i):
        p, d = find(is_plate), find(is_pud)
        half = max(d.size[:2]) / 2
        extra = (0.03, 0.045, 0.02, 0.06, 0.035, 0.05)[i % 6]
        dx = (0.0, 0.015, -0.015, 0.0, 0.025, -0.025)[i % 6]
        robot.place_at(p.pos[0] + dx, p.pos[1] - (p.size[1] / 2 + half + extra))

    def lifted(pred, z0):
        o = find(pred)
        return o.pos[2] > z0 + 0.02

    def move(pred, place, ok, tries=6):
        for i in range(tries):
            if ok():
                return True
            try:
                z0 = find(pred).pos[2]
                robot.grasp(find(pred))
                if not lifted(pred, z0):
                    continue
                place(i)
            except PrimitiveError:
                continue
        return ok()

    for _ in range(3):
        move(is_mug, place_mug, mug_on_plate)
        move(is_pud, place_pud, pud_right)
        if mug_on_plate() and pud_right():
            break
