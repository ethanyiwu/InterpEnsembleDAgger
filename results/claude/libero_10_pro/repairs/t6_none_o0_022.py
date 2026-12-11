def program(robot):
    def objs():
        return [o for o in robot.objects()
                if abs(o.pos[0]) < 1.5 and abs(o.pos[1]) < 1.5 and -0.5 < o.pos[2] < 2.0]

    def find(pred):
        return next(o for o in objs() if pred(o))

    is_plate = lambda o: o.category == "plate"
    is_mug = lambda o: o.category == "mug" and "white" in o.description.lower()
    is_pudding = lambda o: "pudding" in o.description.lower()

    def free_spot(skip, extra=()):
        pts = [tuple(o.pos[:2]) for o in objs() if not skip(o)] + list(extra)
        for x in (-0.15, -0.05, 0.05, 0.15):
            for y in (0.25, -0.25, 0.2, -0.2):
                if all(math.dist((x, y), p) > 0.15 for p in pts):
                    return x, y
        return -0.15, 0.25

    def pick(pred, tries=3):
        for _ in range(tries):
            snap = {o.description: tuple(o.pos) for o in objs()}
            try:
                robot.grasp(find(pred))
            except PrimitiveError:
                continue
            g = robot.gripper_pos()
            moved = [o for o in objs()
                     if math.dist(tuple(o.pos), snap.get(o.description, tuple(o.pos))) > 0.02]
            if not moved or any(pred(o) for o in moved):
                return True
            h = min(moved, key=lambda o: math.dist(tuple(o.pos), g))
            d = h.description
            x, y = free_spot(lambda o: o.description == d)
            try:
                robot.place_at(x, y)
            except PrimitiveError:
                pass
        return False

    def on_plate(o, plate):
        return (abs(o.pos[0] - plate.pos[0]) < plate.size[0] / 2 + 0.02
                and abs(o.pos[1] - plate.pos[1]) < plate.size[1] / 2 + 0.02
                and o.pos[2] > plate.pos[2])

    def right_of(p, plate):
        return (p.pos[1] < plate.pos[1] - plate.size[1] / 2
                and p.pos[1] > plate.pos[1] - 0.3
                and abs(p.pos[0] - plate.pos[0]) < 0.1
                and not on_plate(p, plate))

    def pudding_target():
        plate, mug, pudding = find(is_plate), find(is_mug), find(is_pudding)
        half = max(plate.size[1], mug.size[1]) / 2
        offset = half + max(pudding.size[0], pudding.size[1]) / 2 + 0.03
        return plate.pos[0], plate.pos[1] - offset

    state = {"i": 0, "m": 0}

    def clear_near(target_pred):
        m = find(target_pred)
        plate = find(is_plate)
        others = [o for o in objs()
                  if not (is_mug(o) or is_plate(o) or is_pudding(o)
                          or on_plate(o, plate))]
        if not others:
            return
        o = min(others, key=lambda q: math.dist(q.pos[:2], m.pos[:2]))
        if math.dist(o.pos[:2], m.pos[:2]) > 0.3:
            return
        d = o.description
        same = lambda q: q.description == d
        if pick(same, 2):
            x, y = free_spot(same, [pudding_target(), tuple(plate.pos[:2]),
                                    tuple(m.pos[:2])])
            try:
                robot.place_at(x, y)
            except PrimitiveError:
                pass

    def do_mug():
        before = tuple(find(is_mug).pos)
        if not pick(is_mug):
            clear_near(is_mug)
            return False
        p = find(is_plate)
        try:
            if state["m"] % 2 == 0:
                robot.place_on(p)
            else:
                robot.place_at(p.pos[0], p.pos[1])
        except PrimitiveError:
            state["m"] += 1
            return False
        state["m"] += 1
        m = find(is_mug)
        return on_plate(m, find(is_plate)) or math.dist(tuple(m.pos), before) < 0.01

    def do_pudding():
        before = tuple(find(is_pudding).pos)
        tx, ty = pudding_target()
        cands = [(tx, ty), (tx, ty - 0.03), (tx - 0.04, ty), (tx + 0.04, ty)]
        if not pick(is_pudding):
            clear_near(is_pudding)
            return False
        cx, cy = cands[state["i"] % len(cands)]
        state["i"] += 1
        try:
            robot.place_at(cx, cy)
        except PrimitiveError:
            return False
        q = find(is_pudding)
        return right_of(q, find(is_plate)) or math.dist(tuple(q.pos), before) < 0.01

    mug_done = pud_done = False
    for _ in range(8):
        plate, mug, pudding = find(is_plate), find(is_mug), find(is_pudding)
        mug_done = mug_done or on_plate(mug, plate)
        pud_done = pud_done or right_of(pudding, plate)
        if mug_done and pud_done:
            break
        if not mug_done:
            mug_done = do_mug()
        if not pud_done:
            pud_done = do_pudding()
