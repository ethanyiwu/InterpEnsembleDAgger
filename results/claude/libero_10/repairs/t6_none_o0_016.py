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

    def pud_target():
        p, m, d = find(is_plate), find(is_mug), find(is_pudding)
        edge = p.pos[1] - p.size[1] / 2
        if mug_ok():
            edge = min(edge, m.pos[1] - max(m.size[0], m.size[1]) / 2)
        return p.pos[0], edge - max(d.size[0], d.size[1]) / 2 - 0.03

    def do(pred, place, ok):
        for _ in range(3):
            try:
                robot.grasp(find(pred))
            except PrimitiveError:
                continue
            try:
                place()
            except PrimitiveError:
                pass
            if ok():
                return True
        return False

    for _ in range(2):
        if not mug_ok():
            do(is_mug, lambda: robot.place_on(find(is_plate)), mug_ok)
        if not pud_ok():
            do(is_pudding, lambda: robot.place_at(*pud_target()), pud_ok)
        if mug_ok() and pud_ok():
            break
