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
        maybe_held = False
        for _ in range(tries):
            snap = {o.description: tuple(o.pos) for o in objs()}
            target = find(pred)
            try:
                robot.grasp(target)
            except PrimitiveError:
                if maybe_held:
                    return True
                continue
            maybe_held = False
            g = robot.gripper_pos()
            moved = [o for o in objs()
                     if math.dist(tuple(o.pos), snap.get(o.description, tuple(o.pos))) > 0.02]
            if any(pred(o) for o in moved):
                return True
            if not moved:
                t = find(pred)
                if math.dist(tuple(g[:2]), tuple(t.pos[:2])) < 0.08:
                    return True
                maybe_held = True
                continue
            h = min(moved, key=lambda o: math.dist(tuple(o.pos), g))
            d = h.description
            x, y = free_spot(lambda o: o.description == d)
            try:
                robot.place_at(x, y)
            except PrimitiveError:
                pass
        return maybe_held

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

    def do_pudding():
        tx, ty = pudding_target()
        cands = [(tx, ty), (tx, ty - 0.03), (tx - 0.04, ty), (tx + 0.04, ty)]
        if not pick(is_pudding):
            return False
        cx, cy = cands[state["i"] % len(cands)]
        state["i"] += 1
        try:
            robot.place_at(cx, cy)
        except PrimitiveError:
            pass
        return True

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

    for _ in range(12):
        plate, mug, pudding = find(is_plate), find(is_mug), find(is_pudding)
        mug_done = on_plate(mug, plate)
        pud_done = right_of(pudding, plate)
        if mug_done and pud_done:
            break
        if not mug_done:
            before = tuple(mug.pos)
            if pick(is_mug):
                p = find(is_plate)
                try:
                    if state["m"] % 2 == 0:
                        robot.place_on(p)
                    else:
                        robot.place_at(p.pos[0], p.pos[1])
                except PrimitiveError:
                    pass
                state["m"] += 1
                if math.dist(tuple(find(is_mug).pos), before) < 0.01:
                    clear_near(is_mug)
                continue
            if not pud_done and do_pudding():
                continue
            clear_near(is_mug)
            continue
        before = tuple(pudding.pos)
        if not do_pudding() or math.dist(tuple(find(is_pudding).pos), before) < 0.01:
            clear_near(is_pudding)
