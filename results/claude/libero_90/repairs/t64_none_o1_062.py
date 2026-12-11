def program(robot):
    def bowls():
        return [o for o in robot.objects() if o.category == "bowl"]

    def tray():
        return next(o for o in robot.objects() if o.category == "tray")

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
        l = min(b, key=lambda o: d2(o.pos, st["L"]))
        near = [o for o in b if d2(o.pos, l.pos) < 0.05 ** 2]
        l = min(near, key=lambda o: o.pos[2])
        others = [o for o in b if o.pos != l.pos] or [l]
        r = min(others, key=lambda o: d2(o.pos, st["R"]))
        st["L"], st["R"] = l.pos, r.pos
        return l, r

    def on(l, r):
        return (l.pos != r.pos and d2(l.pos, r.pos) < 0.05 ** 2
                and r.pos[2] > l.pos[2])

    def done():
        l, r = find()
        return on(l, r) and in_tray(l) and in_tray(r)

    for i in range(8):
        if done():
            return
        l, r = find()
        try:
            if not in_tray(l):
                if on(l, r):
                    robot.grasp(r)
                    robot.place_at(r0[0], r0[1])
                    st["R"] = r0
                    continue
                robot.grasp(l)
                t = tray()
                if i % 2 == 0:
                    robot.place_on(t)
                else:
                    robot.place_at(t.pos[0], t.pos[1])
                t = tray()
                cand = [o for o in bowls() if in_tray(o)] or bowls()
                st["L"] = min(cand, key=lambda o: d2(o.pos, t.pos)).pos
            else:
                robot.grasp(r)
                robot.place_on(l)
                st["R"] = l.pos
        except PrimitiveError:
            pass
