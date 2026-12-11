def program(robot):
    st = {"h": None, "frozen": False}

    def find(pred):
        return next((o for o in robot.objects() if pred(o)), None)

    is_plate = lambda o: o.category == "plate"
    is_mug = lambda o: o.category == "mug" and "white" in o.description.lower()
    is_pud = lambda o: "pudding" in o.description.lower()
    table = min(o.pos[2] - o.size[2] / 2 for o in robot.objects())

    def call(f, *a):
        try:
            f(*a)
            return True
        except PrimitiveError:
            return False

    def free_spot(skip):
        p = find(is_plate)
        px, py = p.pos[:2]
        avoid = [o.pos[:2] for o in robot.objects() if o.description != skip]
        avoid += [(px, py - 0.12), (px, py - 0.18)]
        cands = [(cx, cy) for cx in [-0.2, -0.1, 0.0, 0.1]
                 for cy in [-0.25, -0.15, -0.05, 0.05, 0.15, 0.25]]
        return max(cands, key=lambda c: min(math.dist(c, a) for a in avoid))

    def place(f, *a):
        if call(f, *a) or call(robot.place_at, *free_spot(st["h"])):
            st["h"] = None

    def try_at(pts):
        return any(call(robot.place_at, *c) for c in pts)

    def tgt(margin=0.03):
        p, d = find(is_plate), find(is_pud)
        return p.pos[0], p.pos[1] - p.size[1] / 2 - d.size[1] / 2 - margin

    def pud_pts(m=0.03):
        x, y = tgt(m)
        return [(x, y), (x - 0.03, y), (x, y - 0.02), (x - 0.05, y + 0.01)]

    def grasp(pred):
        o = find(pred)
        if st["h"] == o.description:
            return True
        if st["h"] is not None:
            place(robot.place_at, *free_spot(st["h"]))
        g0 = tuple(robot.gripper_pos())
        if not call(robot.grasp, o):
            return False
        st["h"] = o.description
        n = find(pred)
        if tuple(robot.gripper_pos()) == g0 and tuple(n.pos) == tuple(o.pos):
            st["frozen"] = True
        return True

    def mug_ok():
        m, p = find(is_mug), find(is_plate)
        return (st["h"] != m.description and
                abs(m.pos[0] - p.pos[0]) < 0.45 * p.size[0] and
                abs(m.pos[1] - p.pos[1]) < 0.45 * p.size[1] and
                m.pos[2] - m.size[2] / 2 > p.pos[2] - p.size[2] / 2 + 0.003)

    def pud_ok():
        d, p = find(is_pud), find(is_plate)
        gap = (p.pos[1] - p.size[1] / 2) - d.pos[1]
        return (st["h"] != d.description and 0.005 < gap < 0.09 and
                d.pos[2] - d.size[2] / 2 < table + 0.02 and
                abs(d.pos[0] - p.pos[0]) < 0.4 * p.size[0])

    def move_plate():
        others = [o.pos[:2] for o in robot.objects() if not is_plate(o)]
        cands = [(cx, cy) for cx in [-0.1, -0.05, 0.0, 0.05]
                 for cy in [-0.05, 0.0, 0.05, 0.1]]
        best = max(cands, key=lambda c: min(
            min(math.dist(c, a), math.dist((c[0], c[1] - 0.14), a)) for a in others))
        if grasp(is_plate) and not st["frozen"]:
            place(robot.place_at, *best)

    for k in range(6):
        if not mug_ok():
            if k in (2, 4) and find(is_plate).pos[0] > 0.1:
                move_plate()
                if st["frozen"]:
                    break
            if grasp(is_mug):
                if st["frozen"]:
                    break
                p = find(is_plate)
                if k % 2 == 0:
                    place(robot.place_on, p)
                else:
                    place(robot.place_at, *p.pos[:2])
        if mug_ok() and not pud_ok():
            if grasp(is_pud):
                if st["frozen"]:
                    break
                if try_at(pud_pts([0.03, 0.04, 0.025][k % 3])):
                    st["h"] = None
                else:
                    place(robot.place_at, *free_spot(st["h"]))
        if mug_ok() and pud_ok():
            break

    if st["frozen"]:
        p = find(is_plate)
        pts = pud_pts()
        h = st["h"]
        if h == p.description:
            call(robot.place_at, *p.pos[:2])
            h = None
        elif h == find(is_pud).description:
            call(robot.place_at, *free_spot(h))
            h = None
        steps = [(is_mug, lambda: call(robot.place_on, p)), (is_pud, lambda: try_at(pts))]
        for pred, f in steps:
            o = find(pred)
            for _ in range(3):
                if (h == o.description or call(robot.grasp, o)) and f():
                    break
                h = None
            h = None
    elif st["h"] is not None:
        place(robot.place_at, *free_spot(st["h"]))
