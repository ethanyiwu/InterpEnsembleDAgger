def program(robot):
    def scene():
        objs = robot.objects()
        return [o for o in objs if o.category == "bowl"], next(o for o in objs if o.category == "tray")

    def xy(p, q):
        return math.hypot(p[0] - q[0], p[1] - q[1])

    def d3(p, q):
        return math.sqrt(sum((a - b) ** 2 for a, b in zip(p, q)))

    def in_tray(o, t):
        return (abs(o.pos[0] - t.pos[0]) < t.size[0] / 2 + 0.01 and
                abs(o.pos[1] - t.pos[1]) < t.size[1] / 2 + 0.01)

    def on(a, b):
        d = xy(a.pos, b.pos)
        dz = a.pos[2] - b.pos[2]
        return d < 0.08 and (dz > 0.002 or (d < 0.04 and abs(dz) <= 0.002))

    bowls, tray = scene()
    if len(bowls) < 2:
        return
    st = {"l": max(bowls, key=lambda o: o.pos[1]).pos,
          "r": min(bowls, key=lambda o: o.pos[1]).pos}

    def locate(moved=None):
        bs, t = scene()
        g = robot.gripper_pos()
        if moved == "both":
            a, b = sorted(bs, key=lambda o: xy(o.pos, g))[:2]
            if on(a, b) or on(b, a):
                l, r = (a, b) if a.pos[2] > b.pos[2] else (b, a)
                st["l"], st["r"] = l.pos, r.pos
                return l, r, t
            moved = "r"
        if moved:
            fixed = "r" if moved == "l" else "l"
            f = min(bs, key=lambda o: d3(o.pos, st[fixed]))
            m = min([o for o in bs if o is not f], key=lambda o: xy(o.pos, g))
            l, r = (m, f) if moved == "l" else (f, m)
        else:
            l = min(bs, key=lambda o: d3(o.pos, st["l"]))
            r = min([o for o in bs if o is not l], key=lambda o: d3(o.pos, st["r"]))
        st["l"], st["r"] = l.pos, r.pos
        return l, r, t

    def release(home):
        gx, gy, _ = robot.gripper_pos()
        for x, y in [(home[0], home[1]), (gx, gy), (home[0] + 0.05, home[1]), (home[0] - 0.05, home[1])]:
            try:
                robot.place_at(x, y)
                return
            except Exception:
                pass

    def put(target, k, home, is_tray):
        offs = ([None, (0, 0), (0.05, 0), (-0.05, 0), (0, -0.02), (0.03, -0.02)] if is_tray
                else [None, (0, 0), (0.01, 0), (-0.01, 0), (0, 0.01), (0, -0.01)])
        o = offs[k % len(offs)]
        try:
            if o is None:
                robot.place_on(target)
            else:
                robot.place_at(target.pos[0] + o[0], target.pos[1] + o[1])
        except Exception:
            release(home)

    cnt = {"stack": 0, "tray": 0, "carry": 0}
    mode = "stack"
    l, r, t = locate()
    for _ in range(40):
        if on(l, r) and in_tray(l, t) and in_tray(r, t):
            return
        stacked = on(l, r)
        if stacked or on(r, l) or (mode == "tray" and not in_tray(r, t)):
            want = "r"
        else:
            want = "l"
        other = "r" if want == "l" else "l"
        obj = l if want == "l" else r
        home = obj.pos
        try:
            robot.grasp(obj)
        except Exception:
            cnt["stack" if want == "l" else "tray"] += 1
            if cnt["stack"] >= 6:
                mode = "tray"
            l, r, t = locate()
            continue
        held = want
        g = robot.gripper_pos()
        if not stacked and xy(g, st[other]) + 0.03 < xy(g, st[want]):
            held, home = other, st[other]
            mode = "tray"
        if held == "r":
            phase = "carry" if stacked else "tray"
            put(t, cnt[phase], home, True)
            cnt[phase] += 1
        else:
            put(r, cnt["stack"], home, False)
            cnt["stack"] += 1
            if cnt["stack"] >= 6 and not in_tray(r, t):
                mode = "tray"
        l, r, t = locate("both" if (stacked and held == "r") else held)
