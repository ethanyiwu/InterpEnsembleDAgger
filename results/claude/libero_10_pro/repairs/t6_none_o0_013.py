def program(robot):
    def find(pred):
        return next(o for o in robot.objects() if pred(o))

    is_plate = lambda o: o.category == "plate"
    is_mug = lambda o: o.category == "mug" and "white" in o.description.lower()
    is_pudding = lambda o: "pudding" in o.description.lower()

    def held_other(pred):
        g = robot.gripper_pos()
        best, bd = None, 0.1
        for o in robot.objects():
            d = math.dist(o.pos, g)
            if not pred(o) and d < bd:
                best, bd = o, d
        return best

    def free_spot(skip, extra=()):
        pts = [o.pos[:2] for o in robot.objects() if not skip(o)] + list(extra)
        for x in (-0.15, -0.05, 0.05, 0.15):
            for y in (0.25, -0.25, 0.2, -0.2):
                if all(math.dist((x, y), p) > 0.15 for p in pts):
                    return x, y
        return -0.15, 0.25

    def is_held(pred, start):
        o = find(pred)
        g = robot.gripper_pos()
        lifted = o.pos[2] > start[2] + 0.02
        moved = math.dist(o.pos, start) > 0.02 and math.dist(o.pos, g) < 0.08
        return lifted or moved

    def pick(pred, tries=3):
        for _ in range(tries):
            target = find(pred)
            start = target.pos
            try:
                robot.grasp(target)
            except PrimitiveError:
                continue
            if is_held(pred, start):
                return True
            h = held_other(pred)
            if h is not None:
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

    state = {"i": 0}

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
        others = [o for o in robot.objects()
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
            x, y = free_spot(same, [pudding_target(), plate.pos[:2]])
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
            if pick(is_mug):
                try:
                    robot.place_on(find(is_plate))
                except PrimitiveError:
                    pass
                continue
            if not pud_done and do_pudding():
                continue
            clear_near(is_mug)
            continue
        if not do_pudding():
            clear_near(is_pudding)
