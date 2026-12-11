def program(robot):
    def objs():
        return [o for o in robot.objects()
                if abs(o.pos[0]) < 1.5 and abs(o.pos[1]) < 1.5 and -0.5 < o.pos[2] < 2.0]

    def find(pred):
        return next(o for o in objs() if pred(o))

    is_plate = lambda o: o.category == "plate"
    is_mug = lambda o: o.category == "mug" and "white" in o.description.lower()
    is_pudding = lambda o: "pudding" in o.description.lower()

    def on_plate(o, p, tol):
        return (abs(o.pos[0] - p.pos[0]) < p.size[0] / 2 + tol
                and abs(o.pos[1] - p.pos[1]) < p.size[1] / 2 + tol
                and o.pos[2] > p.pos[2])

    def mug_ok():
        m, p = find(is_mug), find(is_plate)
        tol = max(0.04, (max(m.size[0], m.size[1]) - min(p.size[0], p.size[1])) / 2 + 0.04)
        return on_plate(m, p, tol)

    def pud_ok():
        q, p = find(is_pudding), find(is_plate)
        dy = p.pos[1] - q.pos[1]
        return (p.size[1] / 2 < dy < p.size[1] / 2 + 0.1
                and abs(q.pos[0] - p.pos[0]) < 0.06 and not on_plate(q, p, 0.0))

    def free_spot(skip):
        p = find(is_plate)
        pts = [tuple(o.pos[:2]) for o in objs() if not skip(o)]
        pts.append((p.pos[0], p.pos[1] - 0.12))
        for x in (-0.15, -0.05, 0.05, 0.15):
            for y in (0.25, -0.25, 0.2, -0.2):
                if all(math.dist((x, y), q) > 0.15 for q in pts):
                    return x, y
        return -0.15, 0.25

    def clear_near(pred):
        t, pz = find(pred), find(is_plate).pos[2]
        others = [o for o in objs() if not (is_mug(o) or is_plate(o) or is_pudding(o))
                  and abs(o.pos[2] - pz) < 0.3]
        if not others:
            return
        w = min(others, key=lambda o: math.dist(o.pos[:2], t.pos[:2]))
        if math.dist(w.pos[:2], t.pos[:2]) > 0.25:
            return
        d = w.description
        try:
            robot.grasp(w)
            robot.place_at(*free_spot(lambda o: o.description == d))
        except PrimitiveError:
            pass

    def do_mug():
        for i in range(4):
            if mug_ok():
                return
            before = tuple(find(is_mug).pos)
            try:
                robot.grasp(find(is_mug))
            except PrimitiveError:
                clear_near(is_mug)
                continue
            p = find(is_plate)
            try:
                robot.place_on(p)
            except PrimitiveError:
                try:
                    robot.place_at(p.pos[0], p.pos[1])
                except PrimitiveError:
                    pass
            if math.dist(tuple(find(is_mug).pos), before) < 0.02 and i >= 1:
                clear_near(is_mug)

    def do_pudding():
        p, q = find(is_plate), find(is_pudding)
        ty = p.pos[1] - p.size[1] / 2 - min(q.size[0], q.size[1]) / 2 - 0.035
        targets = [(p.pos[0], ty), (p.pos[0], ty - 0.02),
                   (p.pos[0] - 0.02, ty - 0.01), (p.pos[0] + 0.02, ty - 0.01)]
        for i, t in enumerate(targets):
            if pud_ok():
                return
            before = tuple(find(is_pudding).pos)
            try:
                robot.grasp(find(is_pudding))
                robot.place_at(*t)
            except PrimitiveError:
                clear_near(is_pudding)
                continue
            if math.dist(tuple(find(is_pudding).pos), before) < 0.02 and i >= 1:
                clear_near(is_pudding)

    for _ in range(3):
        do_mug()
        do_pudding()
        if mug_ok() and pud_ok():
            break
