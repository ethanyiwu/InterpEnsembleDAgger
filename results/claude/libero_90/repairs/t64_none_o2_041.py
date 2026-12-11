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

    ok = [0]

    def do(f, *a):
        try:
            f(*a)
        except PrimitiveError:
            return False
        if f != robot.grasp:
            ok[0] += 1
        return True

    def snap():
        return sorted(tuple(o.pos) for o in robot.objects())

    s0 = snap()
    home = robot.gripper_pos()

    def free_spots(o, away):
        others = [q for q in robot.objects()
                  if q.pos != o.pos and q.pos[2] < o.pos[2] + 0.08]
        cand = []
        for r in (0.12, 0.16, 0.2, 0.25):
            for k in range(16):
                a = 2 * math.pi * k / 16
                x, y = o.pos[0] + r * math.cos(a), o.pos[1] + r * math.sin(a)
                if abs(x - home[0]) > 0.25 or abs(y - home[1]) > 0.3:
                    continue
                c = min([clearance(x, y, o, q) for q in others] or [1.0])
                far = min((x - p[0]) ** 2 + (y - p[1]) ** 2 for p in away)
                h = math.hypot(x - home[0], y - home[1])
                cand.append(((c >= 0.05, min(far, 0.04), c >= 0.03, -h), (x, y)))
        cand.sort(reverse=True)
        return [p for _, p in cand]

    def put_away(o, away):
        for x, y in free_spots(o, away)[:4] + [(o.pos[0], o.pos[1])]:
            if do(robot.place_at, x, y):
                return True
        return False

    def move_away(q, n=5):
        for _ in range(n):
            if do(robot.grasp, q):
                put_away(q, [tray().pos] + [b.pos for b in objs("bowl")])
                return True
        return False

    def move_tray():
        t = tray()
        others = [q for q in robot.objects() if q.pos != t.pos]
        g = lambda x, y: math.sqrt((x - home[0]) ** 2 + (y - home[1]) ** 2)
        c = [(g(x, y), x, y)
             for x in [i * 0.02 for i in range(-15, 16)]
             for y in [j * 0.02 for j in range(-15, 16)]
             if min([clearance(x, y, t, q) for q in others] or [1.0]) >= 0.03]
        if not c:
            return
        k, x, y = min(c)
        if k < g(t.pos[0], t.pos[1]) - 0.03 and do(robot.grasp, t):
            do(robot.place_at, x, y)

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
            move_away(min(near, key=lambda q: d2(q, o.pos)), 3)

    bs = sorted(objs("bowl"), key=lambda o: o.pos[1])
    pos = {"L": tuple(bs[-1].pos), "R": tuple(bs[0].pos)}
    top = [None]

    def blind():
        L, R, t = bs[-1], bs[0], tray()
        for _ in range(3):
            if do(robot.grasp, L):
                if not do(robot.place_on, t):
                    do(robot.place_at, t.pos[0], t.pos[1])
                break
        for _ in range(3):
            if do(robot.grasp, R):
                if not do(robot.place_on, L):
                    do(robot.place_at, L.pos[0], L.pos[1])
                break

    def cur():
        a, b = objs("bowl")[:2]
        if d2(a, b.pos) < 0.03 ** 2:
            tk = top[0] or ("L" if pos["L"][2] > pos["R"][2] else "R")
            lo, hi = sorted((a, b), key=lambda o: o.pos[2])
            return (hi, lo) if tk == "L" else (lo, hi)
        if d2(a, pos["L"]) + d2(b, pos["R"]) <= d2(b, pos["L"]) + d2(a, pos["R"]):
            return a, b
        return b, a

    def moved(k):
        o = "R" if k == "L" else "L"
        a, b = objs("bowl")[:2]
        if d2(a, b.pos) < 0.03 ** 2:
            n, m = sorted((a, b), key=lambda q: q.pos[2])
            top[0] = k
        else:
            n = min((a, b), key=lambda q: d2(q, pos[o]))
            m = b if n is a else a
            top[0] = None
        pos[k], pos[o] = tuple(m.pos), tuple(n.pos)

    def grab(key, n=3):
        for k in range(n):
            o = cur()[0 if key == "L" else 1]
            if do(robot.grasp, o):
                return o
            if k >= 1:
                clear_near(o)
        return None

    tries = [0]

    def to_tray(held):
        t = tray()
        opts = [lambda: robot.place_on(t)] + [
            (lambda dx=dx, dy=dy: robot.place_at(t.pos[0] + dx, t.pos[1] + dy))
            for dx, dy in ((0, 0), (-0.07, 0), (0.07, 0), (0, 0.03))]
        n = tries[0]
        tries[0] += 1
        for j in range(len(opts)):
            if do(opts[(n + j) % len(opts)]):
                return
        put_away(held, [t.pos])

    def stack():
        if grab("R", 5):
            L = cur()[0]
            if not do(robot.place_on, L):
                do(robot.place_at, L.pos[0], L.pos[1])
            moved("R")

    def on(a, b, tol):
        return d2(a, b.pos) < 0.05 ** 2 and a.pos[2] > b.pos[2] + tol

    clear_clutter()
    clear_clutter()
    lfail, sfail, pfail, tmoved, nochg = 0, 0, 0, False, 0
    for i in range(30):
        if ok[0] and snap() == s0:
            nochg += 1
            if nochg > 1:
                blind()
                return
            clear_near(tray())
            if not tmoved:
                tmoved = True
                move_tray()
            ok[0] = 0
            s0 = snap()
            continue
        L, R = cur()
        t = tray()
        st = on(R, L, -0.002)
        if st and in_tray(L) and in_tray(R):
            return
        if on(L, R, 0.003):
            o = grab("L")
            if o:
                if in_tray(R):
                    put_away(o, [R.pos, t.pos])
                else:
                    to_tray(o)
                moved("L")
        elif in_tray(R) and not st:
            o = grab("R")
            if o:
                put_away(o, [t.pos, L.pos])
                moved("R")
        elif in_tray(L):
            stack()
        elif st and sfail < 3:
            o = grab("L")
            if o:
                to_tray(o)
                moved("L")
            else:
                sfail += 1
        elif st:
            o = grab("R")
            if o:
                put_away(o, [L.pos, t.pos])
                moved("R")
        elif lfail >= 3:
            stack()
        else:
            clear_clutter()
            o = grab("L")
            if o:
                to_tray(o)
                moved("L")
                if not in_tray(cur()[0]):
                    pfail += 1
                    if pfail >= 2 and not tmoved:
                        tmoved = True
                        move_tray()
                        clear_clutter()
                        tries[0] = 0
            else:
                lfail += 1
