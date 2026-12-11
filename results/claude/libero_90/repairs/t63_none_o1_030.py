def program(robot):
    def bowls():
        return [o for o in robot.objects() if o.category == "bowl"]

    def tray():
        return next(o for o in robot.objects() if o.category == "tray")

    def dxy(p, q):
        return math.hypot(p[0] - q[0], p[1] - q[1])

    def d3(p, q):
        return math.sqrt(sum((a - b) ** 2 for a, b in zip(p, q)))

    def in_tray(o, t):
        return (abs(o.pos[0] - t.pos[0]) < t.size[0] / 2 + 0.01 and
                abs(o.pos[1] - t.pos[1]) < t.size[1] / 2 + 0.01)

    def on(a, b):
        return dxy(a.pos, b.pos) < 0.06 and a.pos[2] > b.pos[2] - 0.002

    bs = bowls()
    if len(bs) < 2:
        return
    st = {"l": max(bs, key=lambda o: o.pos[1]).pos,
          "r": min(bs, key=lambda o: o.pos[1]).pos, "t": (0, 0)}

    def locate(moved=None):
        bs = bowls()
        if moved in ("l", "r"):
            fk = "r" if moved == "l" else "l"
            f = min(bs, key=lambda o: d3(o.pos, st[fk]))
            m = min([o for o in bs if o is not f], key=lambda o: dxy(o.pos, st["t"]))
            d = {fk: f, moved: m}
        elif moved == "both":
            a, b = sorted(bs, key=lambda o: dxy(o.pos, st["t"]))[:2]
            if dxy(a.pos, b.pos) < 0.06:
                d = {"l": a, "r": b} if a.pos[2] > b.pos[2] else {"l": b, "r": a}
            else:
                l = min(bs, key=lambda o: d3(o.pos, st["l"]))
                r = min([o for o in bs if o is not l], key=lambda o: dxy(o.pos, st["t"]))
                d = {"l": l, "r": r}
        else:
            r = min(bs, key=lambda o: d3(o.pos, st["r"]))
            l = min([o for o in bs if o is not r], key=lambda o: d3(o.pos, st["l"]))
            d = {"l": l, "r": r}
        st["l"], st["r"] = d["l"].pos, d["r"].pos
        return d["l"], d["r"]

    def place(obj):
        x, y = obj.pos[0], obj.pos[1]
        st["t"] = (x, y)
        try:
            robot.place_on(obj)
            return
        except Exception:
            pass
        for dx, dy in [(0, 0), (0.03, 0), (-0.03, 0), (0, -0.02), (0, 0.02)]:
            try:
                robot.place_at(x + dx, y + dy)
                return
            except Exception:
                pass

    for k in range(12):
        l, r = locate()
        t = tray()
        if on(l, r) and in_tray(l, t) and in_tray(r, t):
            return
        if on(l, r):
            src, dst, m = r, t, "both"
        elif not in_tray(r, t):
            src, dst, m = r, t, "r"
        else:
            src, dst, m = l, r, "l"
        try:
            robot.grasp(src)
        except Exception:
            continue
        place(dst)
        locate(m)
