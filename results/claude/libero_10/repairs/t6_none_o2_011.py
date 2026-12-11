def program(robot):
    def find(pred):
        return next(o for o in robot.objects() if pred(o))

    is_plate = lambda o: o.category == "plate"
    is_mug = lambda o: o.category == "mug" and "white" in o.description.lower()
    is_pud = lambda o: "pudding" in o.description.lower()

    def held(pred, z0):
        o = find(pred)
        g = robot.gripper_pos()
        return o.pos[2] > z0 + 0.01 or math.dist(g, o.pos) < 0.08

    def move(pred, places, ok):
        for i in range(6):
            if ok():
                return True
            try:
                o = find(pred)
                robot.grasp(o)
                if not held(pred, o.pos[2]):
                    continue
                places[i % len(places)]()
            except PrimitiveError:
                continue
        return ok()

    def mug_on_plate():
        p, m = find(is_plate), find(is_mug)
        return (abs(m.pos[0] - p.pos[0]) < p.size[0] / 2 + 0.03 and
                abs(m.pos[1] - p.pos[1]) < p.size[1] / 2 + 0.03 and m.pos[2] > p.pos[2])

    def edge():
        p, m = find(is_plate), find(is_mug)
        e = p.size[1] / 2
        if mug_on_plate():
            e = max(e, p.pos[1] - m.pos[1] + m.size[1] / 2)
        return e

    def target(extra):
        p, d = find(is_plate), find(is_pud)
        return p.pos[0], p.pos[1] - (edge() + max(d.size[:2]) / 2 + extra)

    def pud_right():
        p, d = find(is_plate), find(is_pud)
        off = p.pos[1] - d.pos[1]
        return (abs(d.pos[0] - p.pos[0]) < p.size[0] / 2 + 0.04 and
                p.size[1] / 2 < off < edge() + 0.15)

    def mug_places():
        def a():
            robot.place_on(find(is_plate))
        def b():
            p = find(is_plate)
            robot.place_at(p.pos[0], p.pos[1])
        return [a, b]

    def pud_places():
        def mk(extra):
            def f():
                tx, ty = target(extra)
                robot.place_at(tx, ty)
            return f
        return [mk(0.03), mk(0.05), mk(0.02)]

    for _ in range(3):
        move(is_mug, mug_places(), mug_on_plate)
        move(is_pud, pud_places(), pud_right)
        if mug_on_plate() and pud_right():
            break
