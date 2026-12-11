def program(robot):
    st = {"h": None}

    class Frozen(Exception):
        pass

    def find(pred):
        return next((o for o in robot.objects() if pred(o)), None)

    is_plate = lambda o: o.category == "plate"
    is_mug = lambda o: o.category == "mug" and "white" in o.description.lower()
    is_pud = lambda o: "pudding" in o.description.lower()
    table = min(o.pos[2] - o.size[2] / 2 for o in robot.objects())

    def geo_held(o):
        lifted = o.pos[2] - o.size[2] / 2 > table + 0.04
        return lifted and math.dist(robot.gripper_pos(), o.pos) < max(o.size) + 0.05

    def held(o):
        return st["h"] == o.description or geo_held(o)

    def holding():
        if st["h"] is not None:
            o = find(lambda o: o.description == st["h"])
            if o is not None:
                return o
        return next((o for o in robot.objects() if geo_held(o)), None)

    def do_grasp(o):
        g0 = tuple(robot.gripper_pos())
        robot.grasp(o)
        st["h"] = o.description
        n = find(lambda x: x.description == o.description)
        if tuple(robot.gripper_pos()) == g0 and n is not None and tuple(n.pos) == tuple(o.pos):
            raise Frozen()

    def do_place(f, *a):
        h = holding()
        try:
            f(*a)
            st["h"] = None
        except PrimitiveError:
            if h is None or not geo_held(h):
                st["h"] = None

    def mug_ok():
        m, p = find(is_mug), find(is_plate)
        p_bot = p.pos[2] - p.size[2] / 2
        return (abs(m.pos[0] - p.pos[0]) < 0.45 * p.size[0] and
                abs(m.pos[1] - p.pos[1]) < 0.45 * p.size[1] and
                m.pos[2] - m.size[2] / 2 > p_bot + 0.003 and not held(m))

    def pud_ok():
        d, p = find(is_pud), find(is_plate)
        gap = (p.pos[1] - p.size[1] / 2) - d.pos[1]
        on_table = d.pos[2] - d.size[2] / 2 < table + 0.02
        return (0.005 < gap < 0.09 and on_table and
                abs(d.pos[0] - p.pos[0]) < 0.4 * p.size[0] and not held(d))

    def free_spot(skip):
        p = find(is_plate)
        px, py = p.pos[:2]
        avoid = [o.pos[:2] for o in robot.objects() if o.description != skip]
        avoid += [(px, py - 0.12), (px, py - 0.18)]
        cands = [(cx, cy) for cx in [-0.2, -0.1, 0.0, 0.1]
                 for cy in [-0.25, -0.15, -0.05, 0.05, 0.15, 0.25]]
        return max(cands, key=lambda c: min(math.dist(c, a) for a in avoid))

    def put_away():
        h = holding()
        if h is not None:
            do_place(robot.place_at, *free_spot(h.description))

    def grab(pred):
        for _ in range(3):
            o = find(pred)
            if held(o):
                return True
            if holding() is not None:
                put_away()
            try:
                do_grasp(o)
                return True
            except PrimitiveError:
                continue
        return False

    def comp(pred, x, y):
        o, g = find(pred), robot.gripper_pos()
        return x + g[0] - o.pos[0], y + g[1] - o.pos[1]

    def place_mug(i):
        p = find(is_plate)
        px, py = p.pos[:2]
        if i % 3 == 0:
            do_place(robot.place_on, p)
        elif i % 3 == 1:
            do_place(robot.place_at, *comp(is_mug, px, py))
        else:
            do_place(robot.place_at, px, py)

    def place_pud(i):
        p, m, d = find(is_plate), find(is_mug), find(is_pud)
        px, py = p.pos[:2]
        edge = py - p.size[1] / 2
        if abs(m.pos[0] - px) < p.size[0] and m.pos[1] < py and not mug_ok():
            edge = min(edge, m.pos[1] - m.size[1] / 2)
        margin = [0.03, 0.04, 0.025, 0.035][i % 4]
        dx = [0.0, -0.01, 0.01, -0.015][i % 4]
        x, y = px + dx, edge - d.size[1] / 2 - margin
        do_place(robot.place_at, *(comp(is_pud, x, y) if i % 2 else (x, y)))

    def attempt(pred, place, ok, tries=6):
        fails = 0
        for i in range(tries):
            if ok():
                return True
            h = holding()
            if h is not None and not pred(h):
                put_away()
            if not grab(pred):
                fails += 1
                if fails >= 2:
                    break
                continue
            place(i)
        put_away()
        return ok()

    def clear_near(pred):
        t = find(pred)
        for o in robot.objects():
            if is_plate(o) or pred(o) or is_pud(o):
                continue
            if math.dist(o.pos[:2], t.pos[:2]) < 0.25:
                put_away()
                try:
                    do_grasp(o)
                except PrimitiveError:
                    continue
                do_place(robot.place_at, *free_spot(o.description))
                put_away()

    def move_plate():
        for j in range(4):
            put_away()
            p = find(is_plate)
            if p.pos[0] <= 0.1:
                break
            others = [o.pos[:2] for o in robot.objects() if not is_plate(o)]
            cands = [(cx, cy) for cx in [-0.1, -0.05, 0.0, 0.05]
                     for cy in [-0.05, 0.0, 0.05, 0.1]]
            best = max(cands, key=lambda c: min(
                min(math.dist(c, a), math.dist((c[0], c[1] - 0.14), a)) for a in others))
            try:
                do_grasp(p)
            except PrimitiveError:
                continue
            tgt = comp(is_plate, *best) if j % 2 == 0 else best
            do_place(robot.place_at, *tgt)
        put_away()

    try:
        for k in range(4):
            if k == 2 and not mug_ok():
                clear_near(is_mug)
            if not mug_ok() and find(is_plate).pos[0] > 0.1:
                move_plate()
            attempt(is_mug, place_mug, mug_ok, 6)
            if mug_ok() or k == 3:
                attempt(is_pud, place_pud, pud_ok, 6)
            if mug_ok() and pud_ok():
                break
        put_away()
    except Frozen:
        p, m, d = find(is_plate), find(is_mug), find(is_pud)
        tgt = (p.pos[0], p.pos[1] - p.size[1] / 2 - d.size[1] / 2 - 0.035)
        h = st["h"]
        try:
            if h == p.description:
                robot.place_at(*p.pos[:2])
            elif h not in (m.description, d.description):
                robot.place_at(*free_spot(h))
        except PrimitiveError:
            pass
        for o, f, a in ((m, robot.place_on, (p,)), (d, robot.place_at, tgt)):
            for _ in range(3):
                try:
                    if h != o.description:
                        robot.grasp(o)
                    h = None
                    f(*a)
                    break
                except PrimitiveError:
                    h = None
