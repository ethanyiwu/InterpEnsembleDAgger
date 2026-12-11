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
    home = st["r"]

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

    def place(obj, is_tray, fails):
        x, y = obj.pos[0], obj.pos[1]
        if is_tray:
            qx, qy = obj.size[0] / 4, obj.size[1] / 4
            pts = [(0, 0), (-qx, 0), (qx, 0), (0, -qy), (0, qy),
                   (-qx, -qy), (qx, -qy)]
            k = fails % len(pts)
            pts = pts[k:] + pts[:k]
        else:
            pts = [(0, 0), (0.03, 0), (-0.03, 0), (0, -0.02), (0, 0.02)]
        if fails == 0 or (not is_tray and fails % 2 == 0):
            st["t"] = (x, y)
            try:
                robot.place_on(obj)
                return
            except Exception:
                pass
        for dx, dy in pts:
            st["t"] = (x + dx, y + dy)
            try:
                robot.place_at(x + dx, y + dy)
                return
            except Exception:
                pass

    fails = 0
    for k in range(16):
        l, r = locate()
        t = tray()
        if on(l, r):
            if in_tray(l, t) and in_tray(r, t):
                return
            src, dst, m = r, t, "both"
        elif in_tray(r, t) and fails >= 2:
            src, dst, m = r, None, "r"
        elif fails >= 3 and not in_tray(r, t):
            src, dst, m = r, t, "r"
        else:
            src, dst, m = l, r, "l"
        p0 = src.pos
        try:
            robot.grasp(src)
        except Exception:
            fails += 1
            continue
        if dst is None:
            st["t"] = (home[0], home[1])
            try:
                robot.place_at(home[0], home[1])
            except Exception:
                pass
        else:
            place(dst, dst is t, fails)
        nl, nr = locate(m)
        nm = nl if m == "l" else nr
        if dxy(nm.pos, p0) < 0.02:
            fails += 1
        else:
            fails = 0
