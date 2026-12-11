def program(robot):
    def objs():
        return [o for o in robot.objects()
                if abs(o.pos[0]) < 1.5 and abs(o.pos[1]) < 1.5 and -0.5 < o.pos[2] < 2.0]

    def find(pred):
        return next(o for o in objs() if pred(o))

    is_plate = lambda o: o.category == "plate"
    is_mug = lambda o: o.category == "mug" and "white" in o.description.lower()
    is_pudding = lambda o: "pudding" in o.description.lower()

    def on_plate(o, plate, tol):
        return (abs(o.pos[0] - plate.pos[0]) < plate.size[0] / 2 + tol
                and abs(o.pos[1] - plate.pos[1]) < plate.size[1] / 2 + tol
                and o.pos[2] > plate.pos[2])

    def mug_ok():
        m, p = find(is_mug), find(is_plate)
        tol = max(0.04, (max(m.size[0], m.size[1]) - min(p.size[0], p.size[1])) / 2 + 0.04)
        return on_plate(m, p, tol)

    def pud_ok():
        q, p = find(is_pudding), find(is_plate)
        return (p.pos[1] - 0.3 < q.pos[1] < p.pos[1] - p.size[1] / 2
                and abs(q.pos[0] - p.pos[0]) < 0.1 and not on_plate(q, p, 0.0))

    state = {"i": 0, "fail": 0}

    def pudding_target():
        p, q = find(is_plate), find(is_pudding)
        half = max(q.size[0], q.size[1]) / 2
        ty = p.pos[1] - p.size[1] / 2 - half - 0.04
        k = state["i"] % 4
        state["i"] += 1
        return [(p.pos[0], ty), (p.pos[0], ty - 0.04),
                (p.pos[0] - 0.03, ty - 0.02), (p.pos[0] + 0.03, ty - 0.02)][k]

    def free_spot(skip):
        p = find(is_plate)
        pts = [tuple(o.pos[:2]) for o in objs() if not skip(o)]
        pts.append((p.pos[0], p.pos[1] - 0.15))
        for x in (-0.15, -0.05, 0.05, 0.15):
            for y in (0.25, -0.25, 0.2, -0.2):
                if all(math.dist((x, y), q) > 0.15 for q in pts):
                    return x, y
        return -0.15, 0.25

    def pick(pred):
        snap = {o.description: tuple(o.pos) for o in objs()}
        try:
            robot.grasp(find(pred))
        except PrimitiveError:
            return False
        g = robot.gripper_pos()
        moved = [o for o in objs()
                 if math.dist(tuple(o.pos), snap.get(o.description, tuple(o.pos))) > 0.02]
        if not moved:
            # grasp reported success but positions not yet updated: assume target is held
            return True
        if any(pred(o) for o in moved):
            return True
        w = min(moved, key=lambda o: math.dist(tuple(o.pos), g))
        d = w.description
        try:
            if is_pudding(w):
                robot.place_at(*pudding_target())
            else:
                robot.place_at(*free_spot(lambda o: o.description == d))
        except PrimitiveError:
            pass
        return False

    def do_pudding():
        if pick(is_pudding):
            try:
                robot.place_at(*pudding_target())
            except PrimitiveError:
                pass

    def clear_near_mug():
        m = find(is_mug)
        others = [o for o in objs() if not is_mug(o) and not is_plate(o) and not is_pudding(o)]
        if not others:
            return
        w = min(others, key=lambda o: math.dist(o.pos[:2], m.pos[:2]))
        d = w.description
        if pick(lambda o: o.description == d):
            try:
                robot.place_at(*free_spot(lambda o: o.description == d))
            except PrimitiveError:
                pass

    for _ in range(25):
        m_ok, p_ok = mug_ok(), pud_ok()
        if m_ok and p_ok:
            break
        if not m_ok:
            before = tuple(find(is_mug).pos)
            if pick(is_mug):
                p = find(is_plate)
                try:
                    robot.place_on(p)
                except PrimitiveError:
                    try:
                        robot.place_at(p.pos[0], p.pos[1])
                    except PrimitiveError:
                        pass
                if math.dist(tuple(find(is_mug).pos), before) < 0.02 and not p_ok:
                    do_pudding()
            else:
                state["fail"] += 1
                if not p_ok:
                    do_pudding()
                elif state["fail"] % 2 == 0:
                    clear_near_mug()
        else:
            do_pudding()
