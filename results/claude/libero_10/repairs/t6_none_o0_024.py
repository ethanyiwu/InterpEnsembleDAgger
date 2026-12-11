def program(robot):
    def find(pred):
        return next((o for o in robot.objects() if pred(o)), None)

    is_plate = lambda o: o.category == "plate"
    is_mug = lambda o: o.category == "mug" and "white" in o.description.lower()
    is_pudding = lambda o: "pudding" in o.description.lower()

    def held(o):
        table = min(x.pos[2] - x.size[2] / 2 for x in robot.objects())
        g = robot.gripper_pos()
        lifted = o.pos[2] - o.size[2] / 2 > table + 0.04
        return lifted and math.dist(g, o.pos) < max(o.size) + 0.05

    def holding():
        return next((o for o in robot.objects() if held(o)), None)

    def mug_ok():
        m, p = find(is_mug), find(is_plate)
        return (abs(m.pos[0] - p.pos[0]) < max(p.size[0], m.size[0]) / 2 + 0.02 and
                abs(m.pos[1] - p.pos[1]) < max(p.size[1], m.size[1]) / 2 + 0.02 and
                m.pos[2] - m.size[2] / 2 > p.pos[2] - p.size[2] / 2 and not held(m))

    def pud_ok():
        d, p = find(is_pudding), find(is_plate)
        return (d.pos[1] < p.pos[1] - p.size[1] / 2 and
                abs(d.pos[0] - p.pos[0]) < p.size[0] / 2 + 0.08 and
                p.pos[1] - d.pos[1] < 0.3 and not held(d))

    def mug_place(i):
        p = find(is_plate)
        if i % 2 == 0:
            robot.place_on(p)
        else:
            robot.place_at(p.pos[0], p.pos[1])

    def pud_target(i):
        p, m, d = find(is_plate), find(is_mug), find(is_pudding)
        half_d = max(d.size[0], d.size[1]) / 2
        edge = p.pos[1] - p.size[1] / 2
        if mug_ok():
            edge = min(edge, m.pos[1] - max(m.size[0], m.size[1]) / 2)
        margin = [0.04, 0.06, 0.03, 0.08][i % 4]
        dx = [0.0, -0.02, 0.02, 0.0][i % 4]
        y = max(edge - half_d - margin, p.pos[1] - 0.25)
        return p.pos[0] + dx, y

    def put_down(h):
        try:
            if is_mug(h):
                robot.place_on(find(is_plate))
            elif is_pudding(h):
                robot.place_at(*pud_target(0))
            else:
                robot.place_at(h.pos[0], h.pos[1])
        except PrimitiveError:
            pass

    def do(pred, place, ok):
        for i in range(6):
            h = holding()
            if h is not None and not pred(h):
                put_down(h)
            o = find(pred)
            if not held(o):
                try:
                    robot.grasp(o)
                except PrimitiveError:
                    continue
            try:
                place(i)
            except PrimitiveError:
                pass
            if ok():
                return True
        return False

    for _ in range(3):
        if not mug_ok():
            do(is_mug, mug_place, mug_ok)
        if not pud_ok():
            do(is_pudding, lambda i: robot.place_at(*pud_target(i)), pud_ok)
        if mug_ok() and pud_ok():
            break
    h = holding()
    if h is not None:
        put_down(h)
