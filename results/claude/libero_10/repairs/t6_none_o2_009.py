def program(robot):
    def find(pred):
        return next(o for o in robot.objects() if pred(o))

    is_plate = lambda o: o.category == "plate"
    is_mug = lambda o: o.category == "mug" and "white" in o.description.lower()
    is_pud = lambda o: "pudding" in o.description.lower()

    def held(pred):
        o = find(pred)
        g = robot.gripper_pos()
        return math.dist(g, o.pos) < 0.12

    def move(pred, place, ok):
        for _ in range(3):
            if ok():
                return True
            try:
                robot.grasp(find(pred))
            except PrimitiveError:
                continue
            if not held(pred):
                continue
            try:
                place()
            except PrimitiveError:
                continue
        return ok()

    def mug_on_plate():
        p, m = find(is_plate), find(is_mug)
        return (abs(m.pos[0] - p.pos[0]) < p.size[0] / 2 + 0.02 and
                abs(m.pos[1] - p.pos[1]) < p.size[1] / 2 + 0.02 and m.pos[2] > p.pos[2])

    def edge():
        p, m = find(is_plate), find(is_mug)
        e = p.size[1] / 2
        if mug_on_plate():
            e = max(e, p.pos[1] - m.pos[1] + m.size[1] / 2)
        return e

    def target():
        p, d = find(is_plate), find(is_pud)
        return p.pos[0], p.pos[1] - (edge() + d.size[1] / 2 + 0.03)

    def pud_right():
        p, d = find(is_plate), find(is_pud)
        off = p.pos[1] - d.pos[1]
        return (abs(d.pos[0] - p.pos[0]) < p.size[0] / 2 + 0.03 and
                p.size[1] / 2 < off < edge() + 0.12)

    for _ in range(3):
        move(is_mug, lambda: robot.place_on(find(is_plate)), mug_on_plate)
        tx, ty = target()
        move(is_pud, lambda: robot.place_at(tx, ty), pud_right)
        if mug_on_plate() and pud_right():
            break
