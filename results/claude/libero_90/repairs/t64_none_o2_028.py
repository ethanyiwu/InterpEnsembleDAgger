def program(robot):
    def objs(c):
        return [o for o in robot.objects() if o.category == c]

    def tray():
        return objs("tray")[0]

    def d2(a, p):
        return (a.pos[0] - p[0]) ** 2 + (a.pos[1] - p[1]) ** 2

    def in_tray(o):
        t = tray()
        return (abs(o.pos[0] - t.pos[0]) < t.size[0] / 2 + 0.02
                and abs(o.pos[1] - t.pos[1]) < t.size[1] / 2 + 0.02)

    def clearance(x, y, o, q):
        return max(abs(x - q.pos[0]) - (o.size[0] + q.size[0]) / 2,
                   abs(y - q.pos[1]) - (o.size[1] + q.size[1]) / 2)

    def do(f, *a):
        try:
            f(*a)
            return True
        except PrimitiveError:
            return False

    home = robot.gripper_pos()

    def free_spot(o, away):
        others = [q for q in robot.objects() if q.pos != o.pos]
        best, bk = None, None
        for r in (0.15, 0.2, 0.25, 0.3):
            for k in range(16):
                a = 2 * math.pi * k / 16
                x, y = o.pos[0] + r * math.cos(a), o.pos[1] + r * math.sin(a)
                c = min([clearance(x, y, o, q) for q in others] or [1.0])
                far = min((x - p[0]) ** 2 + (y - p[1]) ** 2 for p in away)
                key = (c >= 0.05, min(far, 0.09), c)
                if bk is None or key > bk:
                    best, bk = (x, y), key
        return best

    def move_away(q):
        for _ in range(3):
            if do(robot.grasp, q):
                spot = free_spot(q, [tray().pos] + [b.pos for b in objs("bowl")])
                do(robot.place_at, *spot)
                return

    def move_tray(central):
        t = tray()
        p = t.pos
        spot = free_spot(t, [b.pos for b in objs("bowl")])
        if central:
            others = [q for q in robot.objects() if q.pos != t.pos]
            g = lambda x, y: math.sqrt((x - home[0]) ** 2 + (y - home[1]) ** 2)
            c = [(g(x, y), x, y)
                 for x in [i * 0.02 for i in range(-15, 16)]
                 for y in [j * 0.02 for j in range(-15, 16)]
                 if min([clearance(x, y, t, q) for q in others] or [1.0]) >= 0.03]
            if not c:
                return False
            k, x, y = min(c)
            if k > g(p[0], p[1]) - 0.03:
                return False
            spot = (x, y)
        for _ in range(3):
            if do(robot.grasp, t):
                do(robot.place_at, *spot)
                break
        return d2(tray(), p) > 0.02 ** 2

    def clear_clutter():
        for q in list(robot.objects()):
            if q.category in ("bowl", "tray"):
                continue
            targets = [b for b in objs("bowl") if not in_tray(b)] + [tray()]
            if any(clearance(q.pos[0], q.pos[1], q, b) < 0.06 for b in targets):
                move_away(q)

    def clear_near(o):
        near = [q for q in robot.objects()
                if q.category not in ("bowl", "tray") and d2(q, o.pos) < 0.3 ** 2]
        if near:
            move_away(min(near, key=lambda q: d2(q, o.pos)))

    bs = sorted(objs("bowl"), key=lambda o: o.pos[1])
    pos = {"L": bs[-1].pos, "R": bs[0].pos}

    def cur(moved=None):
        bb = objs("bowl")
        a, b = bb[0], bb[1]
        if d2(a, b.pos) < 0.05 ** 2 and abs(a.pos[2] - b.pos[2]) > 0.003:
            L, R = sorted((a, b), key=lambda o: o.pos[2])
        elif moved:
            s = "R" if moved == "L" else "L"
            o = min(bb, key=lambda q: d2(q, pos[s]))
            m = b if o is a else a
            L, R = (m, o) if moved == "L" else (o, m)
        elif d2(a, pos["L"]) + d2(b, pos["R"]) <= d2(b, pos["L"]) + d2(a, pos["R"]):
            L, R = a, b
        else:
            L, R = b, a
        pos["L"], pos["R"] = L.pos, R.pos
        return L, R

    def grab(key):
        for k in range(5):
            o = cur()[0 if key == "L" else 1]
            if do(robot.grasp, o):
                return True
            if k == 1:
                clear_near(o)
        return False

    tries = [0]

    def place_tray(held):
        t = tray()
        opts = [lambda: robot.place_on(t)] + [
            (lambda dx=dx: robot.place_at(t.pos[0] + dx, t.pos[1]))
            for dx in (0, -0.07, 0.07)]
        n = tries[0]
        tries[0] += 1
        for j in range(4):
            if do(opts[(n + j) % 4]):
                return
        do(robot.place_at, *free_spot(held, [t.pos]))

    def stuck_at(p):
        return any(d2(b, p) < 0.005 ** 2 and abs(b.pos[2] - p[2]) < 0.005
                   for b in objs("bowl"))

    clear_clutter()
    moved = None
    stuck = 0
    rfail = 0
    first = False
    sfail = 0
    for i in range(30):
        L, R = cur(moved)
        moved = None
        st = d2(R, L.pos) < 0.05 ** 2 and R.pos[2] >= L.pos[2] - 0.002
        if st and in_tray(L) and in_tray(R):
            return
        if not in_tray(L):
            if first and not st and not in_tray(R):
                if grab("R"):
                    L = min(objs("bowl"), key=lambda q: d2(q, pos["L"]))
                    if not do(robot.place_on, L):
                        do(robot.place_at, L.pos[0], L.pos[1])
                    moved = "R"
                    sfail += 1
                    if sfail >= 3:
                        first = False
                continue
            if not first and (st or in_tray(R) or
                              (rfail < 2 and math.sqrt(d2(R, L.pos)) < 0.17)):
                p = R.pos
                if grab("R"):
                    do(robot.place_at, *free_spot(R, [L.pos, tray().pos]))
                    moved = "R"
                    if stuck_at(p):
                        rfail += 1
                continue
            p = L.pos
            if grab("L"):
                place_tray(L)
                moved = None if st else "L"
                if stuck_at(p):
                    stuck += 1
                    if stuck == 2:
                        moved = None
                        if move_tray(True):
                            tries[0] = 0
                        else:
                            first = True
                    elif stuck == 4:
                        first = True
                        moved = None
                    elif stuck == 6:
                        move_tray(False)
                        tries[0] = 0
                        moved = None
                else:
                    stuck = 0
                if tries[0] >= 3 and not st:
                    clear_clutter()
        else:
            if grab("R"):
                L = min(objs("bowl"), key=lambda q: d2(q, pos["L"]))
                if not do(robot.place_on, L):
                    do(robot.place_at, L.pos[0], L.pos[1])
                moved = "R"
