def program(robot):
    def bowls():
        return [o for o in robot.objects() if o.category == "bowl"]

    def tray():
        return next(o for o in robot.objects() if o.category == "tray")

    def d(p, q):
        return sum((a - b) ** 2 for a, b in zip(p, q))

    def d2(p, q):
        return (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2

    def in_tray(o):
        t = tray()
        return (abs(o.pos[0] - t.pos[0]) < t.size[0] / 2 and
                abs(o.pos[1] - t.pos[1]) < t.size[1] / 2)

    bs = bowls()
    r0 = min(bs, key=lambda o: o.pos[1]).pos
    st = {"L": max(bs, key=lambda o: o.pos[1]).pos, "R": r0}

    def find():
        b = bowls()
        l = min(b, key=lambda o: d(o.pos, st["L"]))
        others = [o for o in b if o.pos != l.pos] or [l]
        r = min(others, key=lambda o: d(o.pos, st["R"]))
        st["L"], st["R"] = l.pos, r.pos
        return l, r

    def on(l, r):
        return (l.pos != r.pos and d2(l.pos, r.pos) < 0.05 ** 2
                and r.pos[2] > l.pos[2])

    def do(k, place):
        before = [o.pos for o in bowls()]
        l, r = find()
        try:
            robot.grasp(l if k == "L" else r)
            place()
        except PrimitiveError:
            return
        new = sorted([o.pos for o in bowls()
                      if all(d(o.pos, p) > 1e-6 for p in before)],
                     key=lambda p: p[2])
        if new:
            if k == "L":
                st["L"] = new[0]
            if k == "R" or len(new) > 1:
                st["R"] = new[-1]

    fails = 0
    for i in range(14):
        l, r = find()
        if on(l, r) and in_tray(l) and in_tray(r):
            return
        t = tray()
        cx, cy, sx = t.pos[0], t.pos[1], t.size[0]
        spots = [None, (cx, cy), (cx - sx / 4, cy), (cx + sx / 4, cy)]
        if in_tray(l) or (fails >= 4 and not on(l, r)):
            do("R", lambda: robot.place_on(l))
        elif on(l, r) and fails < 4:
            do("R", lambda: robot.place_at(r0[0], r0[1]))
        else:
            s = spots[fails % 4]
            do("L", (lambda: robot.place_on(t)) if s is None
               else (lambda: robot.place_at(s[0], s[1])))
            if not in_tray(find()[0]):
                fails += 1
