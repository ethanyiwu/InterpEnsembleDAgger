def program(robot):
    def find(pred):
        return next((o for o in robot.objects() if pred(o)), None)

    is_plate = lambda o: o.category == "plate"
    is_mug = lambda o: o.category == "mug" and "white" in o.description.lower()
    is_pudding = lambda o: "pudding" in o.description.lower()
    is_task = lambda o: is_plate(o) or is_mug(o) or is_pudding(o)
    cleared = set()
    stale = [False]

    def held(o):
        table = min(x.pos[2] - x.size[2] / 2 for x in robot.objects())
        g = robot.gripper_pos()
        lifted = o.pos[2] - o.size[2] / 2 > table + 0.04
        return lifted and math.dist(g, o.pos) < max(o.size) + 0.05

    def holding():
        return next((o for o in robot.objects() if held(o)), None)

    def far():
        return find(is_plate).pos[0] > 0.12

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
        if i >= 6:
            if i % 2 == 0:
                robot.place_on(p)
            else:
                robot.place_at(p.pos[0] - [0.07, 0.09][(i // 2) % 2], p.pos[1])
        elif far():
            dx = [-0.04, -0.06, -0.02, -0.05, 0.0, -0.03][i % 6]
            robot.place_at(p.pos[0] + dx, p.pos[1])
        elif i % 2 == 0:
            robot.place_on(p)
        else:
            robot.place_at(p.pos[0], p.pos[1])

    def pud_target(i):
        p, m, d = find(is_plate), find(is_mug), find(is_pudding)
        half_d = max(d.size[0], d.size[1]) / 2
        edge = p.pos[1] - p.size[1] / 2
        if mug_ok():
            edge = min(edge, m.pos[1] - max(m.size[0], m.size[1]) / 2)
        if i >= 6:
            margin = [0.05, 0.07, 0.04, 0.06][i % 4]
            dx = -min(0.12, p.size[0] / 2 + 0.04) - 0.01 * (i % 3)
        elif far():
            margin = [0.03, 0.04, 0.02, 0.05][i % 4]
            dx = [-0.05, -0.07, -0.03, -0.08][i % 4]
        else:
            margin = [0.04, 0.06, 0.03, 0.08][i % 4]
            dx = [0.0, -0.02, 0.02, 0.0][i % 4]
        y = max(edge - half_d - margin, p.pos[1] - 0.25)
        return p.pos[0] + dx, y

    def free_spot(skip):
        objs = [o for o in robot.objects() if o.description != skip]
        avoid = [o.pos[:2] for o in objs] + [pud_target(0), find(is_plate).pos[:2]]
        best, bs = None, -1.0
        for cx in [-0.2, -0.1, 0.0, 0.1]:
            for cy in [-0.25, -0.15, -0.05, 0.05, 0.15, 0.25]:
                s = min(math.dist((cx, cy), a) for a in avoid)
                if s > bs:
                    best, bs = (cx, cy), s
        return best

    def try_grasp(o):
        try:
            robot.grasp(o)
        except PrimitiveError:
            return False
        return True

    def check_stale(desc, before):
        # poses are stale only if the object still reports its exact pre-grasp
        # pose after a full grasp + place cycle
        n = find(lambda x: x.description == desc)
        if before is not None and n is not None and tuple(n.pos) == tuple(before):
            stale[0] = True

    def clear_distractors():
        for x in robot.objects():
            if is_task(x) or x.description in cleared:
                continue
            cleared.add(x.description)
            if try_grasp(x):
                try:
                    robot.place_at(*free_spot(x.description))
                except PrimitiveError:
                    pass

    def put_down(h):
        try:
            if is_mug(h):
                mug_place(0)
            elif is_pudding(h):
                robot.place_at(*pud_target(0))
            else:
                robot.place_at(*free_spot(h.description))
        except PrimitiveError:
            pass

    def move_plate():
        h = holding()
        if h is not None:
            put_down(h)
        p0 = tuple(find(is_plate).pos)
        others = [o.pos[:2] for o in robot.objects() if not is_plate(o)]
        score = lambda c: min(min(math.dist(c, a), math.dist((c[0], c[1] - 0.17), a) + 0.03)
                              for a in others)
        cands = [(cx, cy) for cx in [-0.1, -0.05, 0.0, 0.05]
                 for cy in [-0.05, 0.0, 0.05, 0.1, 0.15]]
        tries = sorted(cands, key=score, reverse=True)[:3] + [(p0[0] - 0.08, p0[1])]
        for c in tries:
            pl = find(is_plate)
            before = tuple(pl.pos)
            if try_grasp(pl):
                try:
                    robot.place_at(*(p0[:2] if stale[0] else c))
                except PrimitiveError:
                    pass
                if stale[0]:
                    return
                check_stale(pl.description, before)
                if stale[0]:
                    return
            h = holding()
            if h is not None:
                put_down(h)
            if math.dist(find(is_plate).pos[:2], p0[:2]) > 0.05:
                return

    def do(pred, place, ok):
        for i in range(10):
            h = holding()
            if h is not None and not pred(h):
                put_down(h)
            o = find(pred)
            before = None
            if not held(o):
                if i >= 2:
                    clear_distractors()
                    o = find(pred)
                before = tuple(o.pos)
                if not try_grasp(o):
                    continue
            try:
                place(i)
            except PrimitiveError:
                pass
            if not stale[0]:
                check_stale(o.description, before)
            if stale[0] or ok():
                return True
        return False

    if far() and not mug_ok():
        move_plate()
    for k in range(3):
        if not mug_ok():
            do(is_mug, mug_place, mug_ok)
        if not pud_ok():
            do(is_pudding, lambda i: robot.place_at(*pud_target(i)), pud_ok)
        if stale[0] or (mug_ok() and pud_ok()):
            break
        if k == 0 and not mug_ok():
            move_plate()
    h = holding()
    if h is not None:
        put_down(h)
