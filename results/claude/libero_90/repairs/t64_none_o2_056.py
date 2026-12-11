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

    def do(f, *a):
        try:
            f(*a)
            return True
        except PrimitiveError:
            return False

    home = robot.gripper_pos()

    def spots(o, avoid, cmin):
        others = [q for q in robot.objects() if q.pos != o.pos]
        cand = []
        for i in range(-12, 13):
            for j in range(-12, 13):
                x, y = home[0] + 0.02 * i, home[1] + 0.02 * j
                h = math.hypot(x - home[0], y - home[1])
                if h > 0.24:
                    continue
                c = min([clearance(x, y, o, q) for q in others] or [1.0])
                if c < cmin:
                    continue
                far = min([(x - p[0]) ** 2 + (y - p[1]) ** 2 for p in avoid] or [1.0])
                cand.append(((min(c, 0.06), min(far, 0.03), -h), x, y))
        cand.sort(reverse=True)
        return [(x, y) for _, x, y in cand]

    def put_away(o, avoid):
        for x, y in spots(o, avoid, 0.02)[:4]:
            if do(robot.place_at, x, y):
                return True
        g = robot.gripper_pos()
        return do(robot.place_at, g[0], g[1])

    def move_tray():
        if any(in_tray(b) for b in objs("bowl")):
            return
        t = tray()
        sp = (spots(t, [], 0.05) or spots(t, [], 0.02))[:3]
        if sp and do(robot.grasp, t):
            for x, y in sp:
                if do(robot.place_at, x, y):
                    return
            g = robot.gripper_pos()
            do(robot.place_at, g[0], g[1])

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

    def grab(k, n=2):
        for _ in range(n):
            o = cur()[0 if k == "L" else 1]
            if do(robot.grasp, o):
                return o
        return None

    cnt = {"t": 0, "s": 0, "tf": 0, "carry": 0, "fail": 0, "out": 0, "perch": 0}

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

    def unblock(k):
        L, R = cur()
        o, b = (L, R) if k == "L" else (R, L)
        ko = "R" if k == "L" else "L"
        if (not in_tray(b) and not on(o, b) and not on(b, o)
                and clearance(b.pos[0], b.pos[1], b, o) < 0.1):
            if do(robot.grasp, b):
                put_away(b, [o.pos, tray().pos])
                moved(ko)
                return
        near = [q for q in robot.objects()
                if q.category not in ("bowl", "tray") and d2(q, o.pos) < 0.25 ** 2]
        if near:
            q = min(near, key=lambda q: d2(q, o.pos))
            if do(robot.grasp, q):
                put_away(q, [tray().pos] + [x.pos for x in objs("bowl")])
                return
        t = tray()
        if clearance(o.pos[0], o.pos[1], o, t) < 0.05:
            move_tray()

    for _ in range(30):
        L, R = cur()
        t = tray()
        st = on(R, L)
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
            else:
                unblock("L")
        elif st and cnt["carry"] < 3 and not in_tray(L):
            o = grab("L")
            if o:
                to_tray(o)
                restack()
                if cnt["fail"] >= 2 and not in_tray(cur()[0]):
                    cnt["carry"] += 1
                    move_tray()
                    cnt["t"] = 0
            else:
                cnt["carry"] += 1
        elif in_tray(L):
            if cnt["s"] >= 2 and cnt["out"] < 2:
                o = grab("L")
                if o:
                    put_away(o, [t.pos, R.pos])
                    moved("L")
                    cnt["out"] += 1
                    cnt["s"] = 0
                    cnt["fail"] = max(cnt["fail"], 2)
                    continue
            o = grab("R")
            if o:
                a = lambda: robot.place_on(L)
                b = lambda: robot.place_at(L.pos[0], L.pos[1])
                first, second = (a, b) if cnt["s"] % 2 == 0 else (b, a)
                if not do(first):
                    do(second)
                moved("R")
                Lc, Rc = cur()
                if not on(Rc, Lc):
                    cnt["s"] += 1
            else:
                unblock("R")
        elif in_tray(R) or st:
            o = grab("R")
            if o:
                put_away(o, [t.pos, L.pos])
                moved("R")
            else:
                unblock("R")
        elif cnt["fail"] >= 2:
            if clearance(L.pos[0], L.pos[1], L, t) < 0 and cnt["perch"] < 4:
                cnt["perch"] += 1
                o = grab("L")
                if o:
                    if cnt["perch"] < 3:
                        to_tray(o)
                    else:
                        put_away(o, [t.pos, R.pos])
                    moved("L")
                else:
                    unblock("L")
                continue
            o = grab("R")
            if o:
                if not do(robot.place_on, L):
                    put_away(o, [L.pos, t.pos])
                moved("R")
            else:
                unblock("R")
        else:
            o = grab("L")
            if o:
                to_tray(o)
                moved("L")
                if not in_tray(cur()[0]):
                    cnt["tf"] += 1
                    cnt["fail"] += 1
                    if cnt["tf"] >= 2:
                        move_tray()
                        cnt["tf"] = 0
                        cnt["t"] = 0
            else:
                unblock("L")
