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

    def on_plate(o, plate, tol=0.02):
        return (abs(o.pos[0] - plate.pos[0]) < plate.size[0] / 2 + tol
                and abs(o.pos[1] - plate.pos[1]) < plate.size[1] / 2 + tol
                and o.pos[2] > plate.pos[2])

    def mug_near_plate():
        m, p = find(is_mug), find(is_plate)
        return math.dist(m.pos[:2], p.pos[:2]) < max(p.size[0], p.size[1]) / 2 + 0.06

    def right_of(p, plate):
        return (p.pos[1] < plate.pos[1] - plate.size[1] / 2
                and p.pos[1] > plate.pos[1] - 0.3
                and abs(p.pos[0] - plate.pos[0]) < 0.1
                and not on_plate(p, plate))

    def pudding_target():
        plate, mug, pudding = find(is_plate), find(is_mug), find(is_pudding)
        edge = plate.pos[1] - plate.size[1] / 2
        if math.dist(mug.pos[:2], plate.pos[:2]) < 0.15:
            edge = min(edge, mug.pos[1] - mug.size[1] / 2)
        half = max(pudding.size[0], pudding.size[1]) / 2
        return plate.pos[0], edge - half - 0.04

    state = {"i": 0, "m": 0, "mug_done": False}

    def put_wrong(h):
        d = h.description
        try:
            if is_pudding(h):
                robot.place_at(*pudding_target())
            elif is_mug(h):
                robot.place_on(find(is_plate))
                if mug_near_plate():
                    state["mug_done"] = True
            else:
                robot.place_at(*free_spot(lambda o: o.description == d,
                                          [pudding_target()]))
        except PrimitiveError:
            pass

    def pick(pred, tries=3):
        for _ in range(tries):
            snap = {o.description: tuple(o.pos) for o in objs()}
            target = find(pred)
            try:
                robot.grasp(target)
            except PrimitiveError:
                continue
            g = robot.gripper_pos()
            moved = [o for o in objs()
                     if math.dist(tuple(o.pos), snap.get(o.description, tuple(o.pos))) > 0.02]
            if any(pred(o) for o in moved):
                return True
            if moved:
                put_wrong(min(moved, key=lambda o: math.dist(tuple(o.pos), g)))
        return False

    def clear_near(target_pred):
        m = find(target_pred)
        plate = find(is_plate)
        others = [o for o in objs()
                  if not (target_pred(o) or is_plate(o) or on_plate(o, plate)
                          or (is_mug(o) and state["mug_done"]))
                  and not (is_pudding(o) and right_of(o, plate))]
        if not others:
            return
        o = min(others, key=lambda q: math.dist(q.pos[:2], m.pos[:2]))
        if math.dist(o.pos[:2], m.pos[:2]) > 0.3:
            return
        d = o.description
        same = lambda q: q.description == d
        if pick(same, 2):
            try:
                if is_pudding(o):
                    robot.place_at(*pudding_target())
                else:
                    robot.place_at(*free_spot(same, [pudding_target(), tuple(plate.pos[:2]),
                                                     tuple(m.pos[:2])]))
            except PrimitiveError:
                pass

    def do_mug():
        if not pick(is_mug):
            clear_near(is_mug)
            return
        p = find(is_plate)
        try:
            if state["m"] % 2 == 0:
                robot.place_on(p)
            else:
                robot.place_at(p.pos[0], p.pos[1])
            if mug_near_plate():
                state["mug_done"] = True
        except PrimitiveError:
            pass
        state["m"] += 1

    def do_pudding():
        if not pick(is_pudding):
            clear_near(is_pudding)
            return
        tx, ty = pudding_target()
        cands = [(tx, ty), (tx, ty - 0.04), (tx - 0.03, ty - 0.02), (tx + 0.03, ty - 0.02)]
        cx, cy = cands[state["i"] % len(cands)]
        state["i"] += 1
        try:
            robot.place_at(cx, cy)
        except PrimitiveError:
            pass

    for _ in range(25):
        plate, mug, pudding = find(is_plate), find(is_mug), find(is_pudding)
        tol = max(0.04, (max(mug.size[0], mug.size[1]) - min(plate.size[0], plate.size[1])) / 2 + 0.04)
        mug_ok = on_plate(mug, plate, tol) or state["mug_done"]
        pud_ok = right_of(pudding, plate)
        if mug_ok and pud_ok:
            break
        if not mug_ok:
            do_mug()
        else:
            do_pudding()
