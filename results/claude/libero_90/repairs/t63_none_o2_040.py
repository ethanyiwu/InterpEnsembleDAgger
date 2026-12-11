def program(robot):
    def bowls():
        return [o for o in robot.objects() if o.category == "bowl"]

    def tray():
        return next(o for o in robot.objects() if o.category == "tray")

    def in_tray(o, t):
        return (abs(o.pos[0] - t.pos[0]) < t.size[0] / 2 + 0.01
                and abs(o.pos[1] - t.pos[1]) < t.size[1] / 2 + 0.01)

    def d(p, q):
        return math.dist(p[:2], q[:2])

    def release(old):
        for x, y in [(old[0], old[1])] + [(old[0] + dx, old[1] + dy)
                                          for dx, dy in ((0.08, 0), (-0.08, 0), (0, 0.08), (0, -0.08))]:
            try:
                robot.place_at(x, y)
                return
            except PrimitiveError:
                pass

    def move(o, dest):
        old = o.pos
        held = False
        try:
            robot.grasp(o)
            held = True
            if isinstance(dest, tuple):
                robot.place_at(dest[0], dest[1])
            else:
                robot.place_on(dest)
        except PrimitiveError:
            if held:
                release(old)
        return not any(math.dist(p.pos, old) < 0.005 for p in robot.objects())

    def spot(o, ref):
        t = tray()
        others = [p for p in robot.objects()
                  if p.category != "tray" and math.dist(p.pos, o.pos) > 1e-4]
        spots = [(x / 100, y / 100) for x in range(-20, 21, 4) for y in range(-30, 31, 4)
                 if not (abs(x / 100 - t.pos[0]) < t.size[0] / 2 + 0.06
                         and abs(y / 100 - t.pos[1]) < t.size[1] / 2 + 0.06)]
        good = [s for s in spots if all(d(s, p.pos) > 0.14 for p in others)] or spots
        return min(good, key=lambda s: d(s, ref))

    def gap(s, sz, p):
        return max(abs(s[0] - p.pos[0]) - (sz[0] + p.size[0]) / 2,
                   abs(s[1] - p.pos[1]) - (sz[1] + p.size[1]) / 2)

    def spot2(o, ref):
        others = [p for p in robot.objects() if math.dist(p.pos, o.pos) > 1e-4]
        cand = [(x / 100, y / 100) for x in range(-15, 16, 3) for y in range(-24, 25, 3)]
        return min(cand, key=lambda s: (-min(min([gap(s, o.size, p) for p in others] or [1]), 0.05),
                                        d(s, ref)))

    def relocate(o):
        return move(o, spot2(o, o.pos))

    def clear(tgt):
        t = tray()
        for o in robot.objects():
            if (o.category == "tray" or in_tray(o, t) or math.dist(o.pos, tgt.pos) < 1e-4
                    or d(o.pos, tgt.pos) > 0.16):
                continue
            move(o, spot(o, o.pos))

    def shift(tgt):
        t = tray()
        movers = [o for o in robot.objects()
                  if o.category not in ("bowl", "tray") and not in_tray(o, t)]
        if not movers:
            return
        g = robot.gripper_pos()
        ux, uy = tgt.pos[0] - g[0], tgt.pos[1] - g[1]
        n = math.hypot(ux, uy) or 1.0
        ref = (tgt.pos[0] + 0.2 * ux / n, tgt.pos[1] + 0.2 * uy / n)
        o = min(movers, key=lambda o: d(o.pos, ref))
        move(o, spot(o, ref))

    b0 = sorted(bowls(), key=lambda o: o.pos[1])
    K = [b0[-1].pos, b0[0].pos]  # known positions: [left, right]

    def get():
        a, b = bowls()[:2]
        if d(a.pos, b.pos) < 0.06:
            if a.pos[2] < b.pos[2]:
                a, b = b, a
        elif (math.dist(a.pos, K[1]) + math.dist(b.pos, K[0])
              < math.dist(a.pos, K[0]) + math.dist(b.pos, K[1])):
            a, b = b, a
        K[0], K[1] = a.pos, b.pos
        return a, b

    def tray_spots(t):
        cx, cy = t.pos[0], t.pos[1]
        return [t, (cx, cy)] + [(cx + dx * t.size[0] / 5, cy + dy * t.size[1] / 6)
                                for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1))]

    def done():
        t = tray()
        L, R = get()
        return in_tray(R, t) and in_tray(L, t) and d(L.pos, R.pos) < 0.06

    fails = 0
    for i in range(24):
        t = tray()
        L, R = get()
        if fails >= 12 and not in_tray(R, t):
            L, R = R, L
        stacked = d(L.pos, R.pos) < 0.06
        if in_tray(R, t):
            if stacked:
                break
            tgt, dest = L, (R if i % 2 == 0 else (R.pos[0], R.pos[1]))
        else:
            sp = tray_spots(t)
            tgt, dest = R, sp[i % len(sp)]
        if move(tgt, dest):
            continue
        fails += 1
        k = fails % 3
        if k == 1:
            clear(tgt)
        elif k == 2:
            if tgt is R and not stacked and move(L, R):
                continue
            shift(tgt)
        else:
            shift(tgt)

    if done():
        return

    def core():
        for _ in range(2):
            t = tray()
            L, R = get()
            if not in_tray(R, t):
                move(R, t) or move(R, (t.pos[0], t.pos[1]))
            t = tray()
            L, R = get()
            if in_tray(R, t) and d(L.pos, R.pos) >= 0.06:
                move(L, R) or move(L, (R.pos[0], R.pos[1]))
            if done():
                return True
        return False

    def tidy():
        t = tray()
        for o in robot.objects():
            if o.category not in ("bowl", "tray") and not in_tray(o, t):
                relocate(o)

    def stack_first():
        L, R = get()
        if d(L.pos, R.pos) >= 0.06:
            move(L, R)
        L, R = get()
        t = tray()
        move(R, t) or move(R, (t.pos[0], t.pos[1]))

    steps = [tidy, lambda: relocate(tray()), lambda: relocate(get()[1]),
             lambda: relocate(get()[0]), stack_first, tidy, lambda: relocate(tray())]
    for step in steps:
        step()
        if core():
            return
