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
            d = {"l": a, "r": b} if a.pos[2] > b.pos[2] else {"l": b, "r": a}
        elif moved:
            fx = "r" if moved == "l" else "l"
            f = min(bs, key=lambda o: d3(o.pos, st[fx]))
            m = min([o for o in bs if o is not f], key=lambda o: xy(o.pos, g))
            d = {fx: f, moved: m}
        else:
            r = min(bs, key=lambda o: d3(o.pos, st["r"]))
            l = min([o for o in bs if o is not r], key=lambda o: d3(o.pos, st["l"]))
            d = {"l": l, "r": r}
        st["l"], st["r"] = d["l"].pos, d["r"].pos
        return d["l"], d["r"], t

    def holding():
        bs, _ = scene()
        g = robot.gripper_pos()
        h = min(bs, key=lambda o: d3(o.pos, g))
        n = min([o for o in bs if o is not h],
                key=lambda o: min(d3(o.pos, st["l"]), d3(o.pos, st["r"])))
        return "r" if d3(n.pos, st["l"]) < d3(n.pos, st["r"]) else "l"

    def drop(x, y):
        for dx, dy in [(0, 0), (0.04, 0), (-0.04, 0), (0, -0.04), (0, 0.04)]:
            try:
                robot.place_at(x + dx, y + dy)
                return
            except Exception:
                pass

    def grab(w):
        o = "r" if w == "l" else "l"
        for k in (w, o, w, o):
            l, r, _ = locate()
            try:
                robot.grasp(l if k == "l" else r)
            except Exception:
                continue
            if holding() == w:
                return True
            drop(st[o][0], st[o][1])
            locate(o)
        return False

    def to_tray(t, k):
        offs = [None, (0, 0), (0.05, 0), (-0.05, 0), (0, -0.02), (0.03, -0.02)]
        o = offs[k % len(offs)]
        try:
            if o is None:
                robot.place_on(t)
            else:
                robot.place_at(t.pos[0] + o[0], t.pos[1] + o[1])
        except Exception:
            g = robot.gripper_pos()
            drop(g[0], g[1])

    for k in range(30):
        l, r, t = locate()
        if on(l, r) and in_tray(l, t) and in_tray(r, t):
            return
        if on(l, r):
            try:
                robot.grasp(r)
            except Exception:
                continue
            to_tray(t, k)
            locate("both")
        elif not in_tray(r, t):
            if grab("r"):
                to_tray(t, k)
                locate("r")
        else:
            if grab("l"):
                l, r, t = l, r, t
                try:
                    if k % 2 == 0:
                        robot.place_on(r)
                    else:
                        robot.place_at(r.pos[0], r.pos[1])
                except Exception:
                    drop(r.pos[0], r.pos[1])
                locate("l")
