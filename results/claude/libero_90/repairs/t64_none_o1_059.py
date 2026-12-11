def program(robot):
    def bowls():
        return [o for o in robot.objects() if o.category == "bowl"]

    def tray():
        return next(o for o in robot.objects() if o.category == "tray")

    def d2(p, q, k=2):
        return sum((p[i] - q[i]) ** 2 for i in range(k))

    bs = bowls()
    st = {"L": max(bs, key=lambda o: o.pos[1]).pos,
          "R": min(bs, key=lambda o: o.pos[1]).pos}

    def get(k):
        o = min(bowls(), key=lambda o: d2(o.pos, st[k], 3))
        st[k] = o.pos
        return o

    def in_tray(o):
        t = tray()
        return d2(o.pos, t.pos) < (min(t.size[0], t.size[1]) / 2) ** 2

    def stacked():
        r, l = get("R"), get("L")
        return d2(r.pos, l.pos) < 0.03 ** 2 and r.pos[2] > l.pos[2] + 0.005

    def move(k, target, done, n=4):
        for _ in range(n):
            if done():
                return True
            try:
                robot.grasp(get(k))
                t = target()
                robot.place_on(t)
                st[k] = (t.pos[0], t.pos[1], t.pos[2] + 0.03)
            except PrimitiveError:
                pass
        return done()

    for _ in range(2):
        move("L", tray, lambda: in_tray(get("L")))
        move("R", lambda: get("L"), lambda: stacked())
        if in_tray(get("L")) and stacked():
            break
