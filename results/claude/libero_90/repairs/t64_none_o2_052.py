def program(robot):
    def objs(c):
        return [o for o in robot.objects() if o.category == c]

    def tray():
        return objs("tray")[0]

    def d2(a, p):
        return (a.pos[0] - p[0]) ** 2 + (a.pos[1] - p[1]) ** 2

    def d3(a, p):
        return d2(a, p) + (a.pos[2] - p[2]) ** 2

    def in_tray(o):
        t = tray()
        return all(abs(o.pos[i] - t.pos[i]) < max(t.size[i] / 2 - 0.02, 0.03) for i in (0, 1))

    def on(a, b, tol=-0.002):
        return d2(a, b.pos) < 0.045 ** 2 and a.pos[2] > b.pos[2] + tol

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
        R = max(t.size[0], t.size[1]) / 2 + 0.03
        if any(in_tray(b) or d2(b, t.pos) < R ** 2 for b in objs("bowl")):
            return
        others = [q for q in robot.objects() if q.pos != t.pos]
        g = lambda x, y: math.hypot(x - home[0], y - home[1])
        cl = lambda x, y: min([clearance(x, y, t, q) for q in others] or [1.0])
        grid = [(i * 0.02, j * 0.02) for i in range(-15, 16) for j in range(-15, 16)]
        c = [(g(x, y), x, y) for x, y in grid if cl(x, y) >= 0.07]
        if c and min(c)[0] < g(t.pos[0], t.pos[1]) - 0.03:
            _, x, y = min(c)
        elif cl(t.pos[0], t.pos[1]) < 0.1:
            c = [(g(x, y), x, y) for x, y in grid if cl(x, y) >= 0.1 and g(x, y) < 0.33]
            if not c:
                return
            _, x, y = min(c)
        else:
            return
        if do(robot.grasp, t):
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
    P = {"L": tuple(bs[-1].pos), "R": tuple(bs[0].pos)}

    def cur():
        a, b = objs("bowl")[:2]
        if d3(a, P["L"]) + d3(b, P["R"]) <= d3(b, P["L"]) + d3(a, P["R"]):
            return a, b
        return b, a

    def moved(k):
        o = "R" if k == "L" else "L"
        a, b = objs("bowl")[:2]
        n = min((a, b), key=lambda q: d3(q, P[o]))
        P[k], P[o] = tuple((b if n is a else a).pos), tuple(n.pos)

    def restack():
        a, b = sorted(objs("bowl")[:2], key=lambda q: q.pos[2])
        P["L"], P["R"] = tuple(a.pos), tuple(b.pos)

    def grab(key, n=3):
        for k in range(n):
            o = cur()[0 if key == "L" else 1]
            if do(robot.grasp, o):
                return o
            if key == "L":
                L, R = cur()
                if (not on(R, L) and not on(L, R, 0.003)
                        and clearance(R.pos[0], R.pos[1], R, L) < 0.12
                        and do(robot.grasp, R)):
                    put_away(R, [L.pos, tray().pos])
                    moved("R")
                    continue
            if k >= 1:
                clear_near(o)
        return None

    cnt = {"t": 0, "s": 0}

    def to_tray(held):
        t = tray()
        hx = max(t.size[0] / 2 - 0.065, 0.0)
        hy = max(t.size[1] / 2 - 0.065, 0.0)
        offs = [None, (0, 0), (-hx, 0), (hx, 0), (0, hy), (0, -hy)]
        n = cnt["t"]
        cnt["t"] += 1
        for j in range(len(offs)):
            p = offs[(n + j) % len(offs)]
            if p is None:
                if do(robot.place_on, t):
                    return
            elif do(robot.place_at, t.pos[0] + p[0], t.pos[1] + p[1]):
                return
        put_away(held, [t.pos])

    def stack():
        if grab("R", 5):
            L = cur()[0]
            a = lambda: robot.place_on(L)
            b = lambda: robot.place_at(L.pos[0], L.pos[1])
            first, second = (a, b) if cnt["s"] % 2 == 0 else (b, a)
            good = do(first)
            if not good:
                do(second)
            moved("R")
            Lc, Rc = cur()
            if not good or not on(Rc, Lc):
                cnt["s"] += 1

    clear_clutter()
    clear_clutter()
    lfail, sfail, pfail, tmoved, nochg = 0, 0, 0, False, 0
    for i in range(40):
        L, R = cur()
        t = tray()
        st = on(R, L)
        if st and in_tray(L) and in_tray(R):
            return
        if ok[0] and snap() == s0:
            nochg += 1
            if nochg > 4:
                return
            if nochg > 1:
                lfail = max(lfail, 5)
            clear_near(tray())
            if not tmoved:
                tmoved = True
                move_tray()
            ok[0] = 0
            s0 = snap()
            continue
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
        elif st and (lfail < 5 or sfail >= 3):
            o = grab("R")
            if o:
                put_away(o, [L.pos, t.pos])
                moved("R")
        elif st:
            o = grab("L")
            if o:
                to_tray(o)
                restack()
            else:
                sfail += 1
        elif lfail >= 5:
            stack()
        else:
            clear_clutter()
            if not tmoved and clearance(t.pos[0], t.pos[1], t, L) < 0.05:
                tmoved = True
                move_tray()
                s0 = snap()
                continue
            p0 = tuple(cur()[0].pos)
            o = grab("L")
            if o:
                to_tray(o)
                moved("L")
                Lc = cur()[0]
                if in_tray(Lc):
                    continue
                if d3(Lc, p0) < 0.02 ** 2:
                    lfail += 3
                    if not tmoved:
                        tmoved = True
                        move_tray()
                        clear_clutter()
                        cnt["t"] = 0
                else:
                    pfail += 1
                    if pfail >= 2 and not tmoved:
                        tmoved = True
                        move_tray()
                        clear_clutter()
                        cnt["t"] = 0
            else:
                lfail += 1
