def program(robot):
    def find(pred):
        return next(o for o in robot.objects() if pred(o))

    is_plate = lambda o: o.category == "plate"
    is_mug = lambda o: o.category == "mug" and "white" in o.description.lower()
    is_pud = lambda o: "pudding" in o.description.lower()

    def move(pred, place):
        for _ in range(3):
            try:
                robot.grasp(find(pred))
            except PrimitiveError:
                continue
            try:
                place()
                return True
            except PrimitiveError:
                continue
        return False

    def mug_on_plate():
        p, m = find(is_plate), find(is_mug)
        return (abs(m.pos[0] - p.pos[0]) < p.size[0] / 2 + 0.02 and
                abs(m.pos[1] - p.pos[1]) < p.size[1] / 2 + 0.02 and m.pos[2] > p.pos[2])

    def edge():
        p, m = find(is_plate), find(is_mug)
        return max(p.size[1] / 2, max(m.size[0], m.size[1]) / 2 + 0.01)

    def target():
        p, d = find(is_plate), find(is_pud)
        half = max(d.size[0], d.size[1]) / 2
        return p.pos[0], p.pos[1] - (edge() + half + 0.04)

    def pud_right():
        p, d = find(is_plate), find(is_pud)
        off = p.pos[1] - d.pos[1]
        return (abs(d.pos[0] - p.pos[0]) < p.size[0] / 2 + 0.03 and
                p.size[1] / 2 < off < edge() + 0.15)

    for _ in range(3):
        if not pud_right():
            tx, ty = target()
            move(is_pud, lambda: robot.place_at(tx, ty))
        if not mug_on_plate():
            move(is_mug, lambda: robot.place_on(find(is_plate)))
        if mug_on_plate() and pud_right():
            break
