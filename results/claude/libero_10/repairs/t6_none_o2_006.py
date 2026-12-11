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
        return (abs(m.pos[0] - p.pos[0]) < p.size[0] / 2 and
                abs(m.pos[1] - p.pos[1]) < p.size[1] / 2 and m.pos[2] > p.pos[2])

    def target():
        p, m, d = find(is_plate), find(is_mug), find(is_pud)
        edge = max(p.size[1] / 2, m.size[1] / 2 + 0.01)
        return p.pos[0], p.pos[1] - (edge + d.size[1] / 2 + 0.02)

    def pud_right():
        p, d = find(is_plate), find(is_pud)
        tx, ty = target()
        return (abs(d.pos[0] - p.pos[0]) < p.size[0] / 2 and
                d.pos[1] < p.pos[1] - p.size[1] / 2 and abs(d.pos[1] - ty) < 0.05)

    for _ in range(2):
        if not mug_on_plate():
            move(is_mug, lambda: robot.place_on(find(is_plate)))
        if not pud_right():
            tx, ty = target()
            move(is_pud, lambda: robot.place_at(tx, ty))
        if mug_on_plate() and pud_right():
            break
