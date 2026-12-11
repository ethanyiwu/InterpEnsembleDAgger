def program(robot):
    def find(pred):
        return next(o for o in robot.objects() if pred(o))

    is_plate = lambda o: o.category == "plate"
    is_mug = lambda o: o.category == "mug" and "white" in o.description.lower()
    is_pudding = lambda o: "pudding" in o.description.lower()

    def mug_ok():
        m, p = find(is_mug), find(is_plate)
        return (abs(m.pos[0] - p.pos[0]) < p.size[0] / 2 and
                abs(m.pos[1] - p.pos[1]) < p.size[1] / 2 and
                m.pos[2] > p.pos[2])

    def pud_ok():
        d, p = find(is_pudding), find(is_plate)
        return (d.pos[1] < p.pos[1] - p.size[1] / 2 and
                abs(d.pos[0] - p.pos[0]) < p.size[0] / 2 + 0.05 and
                p.pos[1] - d.pos[1] < 0.25)

    def pud_target(i):
        p, m, d = find(is_plate), find(is_mug), find(is_pudding)
        edge = p.pos[1] - p.size[1] / 2
        if mug_ok():
            edge = min(edge, m.pos[1] - max(m.size[0], m.size[1]) / 2)
        margin = [0.03, 0.06, 0.09, 0.05, 0.05, 0.12][i % 6]
        dx = [0.0, 0.0, 0.0, -0.03, 0.03, 0.0][i % 6]
        y = edge - max(d.size[0], d.size[1]) / 2 - margin
        y = max(y, p.pos[1] - 0.23)
        return p.pos[0] + dx, y

    def mug_place(i):
        p = find(is_plate)
        if i % 2 == 0:
            robot.place_on(p)
        else:
            robot.place_at(p.pos[0], p.pos[1])

    def do(pred, place, ok, start):
        for i in range(start, start + 3):
            try:
                robot.grasp(find(pred))
            except PrimitiveError:
                continue
            try:
                place(i)
            except PrimitiveError:
                pass
            if ok():
                return True
        return False

    for k in range(2):
        if not mug_ok():
            do(is_mug, mug_place, mug_ok, 3 * k)
        if not pud_ok():
            do(is_pudding, lambda i: robot.place_at(*pud_target(i)), pud_ok, 3 * k)
        if mug_ok() and pud_ok():
            break
