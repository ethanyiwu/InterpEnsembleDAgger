def program(robot):
    def bowls():
        return [o for o in robot.objects() if o.category == "bowl"]

    def tray():
        return next(o for o in robot.objects() if o.category == "tray")

    def d2(p, q):
        return (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2

    bs = bowls()
    st = {"L": max(bs, key=lambda o: o.pos[1]).pos,
          "R": min(bs, key=lambda o: o.pos[1]).pos}

    def pair():
        b = bowls()
        l = min(b, key=lambda o: d2(o.pos, st["L"]))
        others = [o for o in b if o.pos != l.pos] or [l]
        r = min(others, key=lambda o: d2(o.pos, st["R"]))
        if d2(l.pos, r.pos) < 0.05 ** 2 and l.pos[2] > r.pos[2]:
            l, r = r, l
        st["L"], st["R"] = l.pos, r.pos
        return l, r

    def in_tray(o):
        t = tray()
        return (abs(o.pos[0] - t.pos[0]) < t.size[0] / 2 and
                abs(o.pos[1] - t.pos[1]) < t.size[1] / 2)

    def stacked():
        l, r = pair()
        return (l.pos != r.pos and d2(l.pos, r.pos) < 0.04 ** 2
                and r.pos[2] > l.pos[2] + 0.005)

    def done():
        return stacked() and all(in_tray(o) for o in bowls())

    def to_tray():
        for i in range(4):
            l, _ = pair()
            if in_tray(l):
                return True
            try:
                robot.grasp(l)
                t = tray()
                if i % 2 == 0:
                    robot.place_on(t)
                else:
                    robot.place_at(t.pos[0], t.pos[1])
            except PrimitiveError:
                pass
            t = tray()
            st["L"] = min(bowls(), key=lambda b: d2(b.pos, t.pos)).pos
        return in_tray(pair()[0])

    def stack():
        for _ in range(4):
            if stacked():
                return True
            l, r = pair()
            try:
                robot.grasp(r)
                robot.place_on(l)
            except PrimitiveError:
                pass
        return stacked()

    for _ in range(2):
        if done():
            break
        if to_tray():
            stack()
        else:
            stack()
            to_tray()
