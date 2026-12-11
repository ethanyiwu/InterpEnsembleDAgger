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
        return all(abs(o.pos[i] - t.pos[i]) < t.size[i] / 2 for i in (0, 1))

    def on(a, b):
        return d2(a, b.pos) < 0.06 ** 2 and a.pos[2] > b.pos[2] + 0.005

    def do(f, *a):
        try:
            f(*a)
            return True
        except PrimitiveError:
            return False

    def snap():
        return sorted(tuple(o.pos) for o in robot.objects())

    home = robot.gripper_pos()

    def free_spot(o):
        others = [q for q in robot.objects() if q.pos != o.pos]
        best = None
        for i in range(-12, 13):
            for j in range(-12, 13):
                x, y = home[0] + 0.02 * i, home[1] + 0.02 * j
                h = math.hypot(x - home[0], y - home[1])
                if h > 0.24:
                    continue
                c = min([max(abs(x - q.pos[0]) - (o.size[0] + q.size[0]) / 2,
                             abs(y - q.pos[1]) - (o.size[1] + q.size[1]) / 2)
                         for q in others] or [1.0])
                if c < 0.02:
                    continue
                k = (min(c, 0.05), -h)
                if best is None or k > best[0]:
                    best = (k, x, y)
        if best:
            return best[1], best[2]
        g = robot.gripper_pos()
        return g[0], g[1]

    def drop(o):
        x, y = free_spot(o)
        if not do(robot.place_at, x, y):
            g = robot.gripper_pos()
            do(robot.place_at, g[0], g[1])

    # "left"/"right" are from the viewer's camera, which faces the robot:
    # the left bowl is the one with the smaller y.
    bs = sorted(objs("bowl"), key=lambda o: o.pos[1])
    P = {"L": tuple(bs[0].pos), "R": tuple(bs[-1].pos)}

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

    def carried():
        a, b = sorted(objs("bowl")[:2], key=lambda q: q.pos[2])
        if on(b, a):
            P["L"], P["R"] = tuple(a.pos), tuple(b.pos)
        else:
            moved("L")

    def grab(k):
        for _ in range(2):
            o = cur()[0 if k == "L" else 1]
            if do(robot.grasp, o):
                return o
        o = cur()[0 if k == "L" else 1]
        near = [q for q in robot.objects()
                if q.category not in ("bowl", "tray") and d2(q, o.pos) < 0.2 ** 2]
        if near:
            q = min(near, key=lambda q: d2(q, o.pos))
            if do(robot.grasp, q):
                drop(q)
        return None

    cnt = {"t": 0, "s": 0, "fail": 0, "carry": 0, "tray": 0, "stack": 0}
    blind = {"L": False, "R": False}
    last = {}

    def to_tray(k):
        t = tray()
        hx = max(t.size[0] / 2 - 0.06, 0.0)
        opts = [(robot.place_on, (t,), (t.pos[0], t.pos[1])),
                (robot.place_at, (t.pos[0], t.pos[1]), (t.pos[0], t.pos[1])),
                (robot.place_at, (t.pos[0] - hx, t.pos[1]), (t.pos[0] - hx, t.pos[1])),
                (robot.place_at, (t.pos[0] + hx, t.pos[1]), (t.pos[0] + hx, t.pos[1]))]
        n = cnt["t"]
        cnt["t"] += 1
        for j in range(len(opts)):
            f, a, xy = opts[(n + j) % len(opts)]
            if do(f, *a):
                last[k] = xy
                carried()
                return True
        drop(cur()[0 if k == "L" else 1])
        carried()
        return False

    for _ in range(20):
        L, R = cur()
        r_ok = on(R, L) or blind["R"] or (blind["L"] and in_tray(R) and R.pos[2] > L.pos[2] + 0.005)
        if r_ok and (in_tray(L) or blind["L"]):
            return
        if on(L, R):
            if grab("L"):
                drop(L)
                moved("L")
        elif on(R, L) or (blind["R"] and not in_tray(L) and not blind["L"]):
            if cnt["carry"] < 2:
                cnt["carry"] += 1
                s0 = snap()
                if grab("L"):
                    ok = to_tray("L")
                    if ok and snap() == s0:
                        blind["L"] = True
            elif grab("R"):
                drop(R)
                moved("R")
                blind["R"] = False
        elif in_tray(L) or blind["L"]:
            s0 = snap()
            if grab("R"):
                if blind["L"] and "L" in last:
                    lx, ly = last["L"]
                    t = tray()
                    fs = [lambda: robot.place_at(lx, ly), lambda: robot.place_on(t)]
                else:
                    a = lambda: robot.place_on(L)
                    b = lambda: robot.place_at(L.pos[0], L.pos[1])
                    fs = [a, b] if cnt["s"] % 2 == 0 else [b, a]
                ok = any(do(f) for f in fs)
                if not ok:
                    drop(cur()[1])
                moved("R")
                Lc, Rc = cur()
                if not on(Rc, Lc):
                    cnt["s"] += 1
                    if ok and snap() == s0:
                        blind["R"] = True
        elif in_tray(R):
            if grab("R"):
                drop(R)
                moved("R")
        elif cnt["stack"] < 2:
            cnt["stack"] += 1
            s0 = snap()
            if grab("R"):
                ok = do(robot.place_on, L) or do(robot.place_at, L.pos[0], L.pos[1])
                moved("R")
                Lc, Rc = cur()
                if not on(Rc, Lc) and ok and snap() == s0:
                    blind["R"] = True
        else:
            s0 = snap()
            if grab("L"):
                ok = to_tray("L")
                if ok and snap() == s0:
                    blind["L"] = True
                    continue
                if not in_tray(cur()[0]):
                    cnt["fail"] += 1
                    if cnt["fail"] >= 3 and cnt["tray"] < 1:
                        cnt["tray"] += 1
                        t = tray()
                        if do(robot.grasp, t):
                            x, y = free_spot(t)
                            if not do(robot.place_at, x, y):
                                g = robot.gripper_pos()
                                do(robot.place_at, g[0], g[1])
