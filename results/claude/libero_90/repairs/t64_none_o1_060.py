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

    def get(k):
        return min(bowls(), key=lambda o: d2(o.pos, st[k]))

    def in_tray(o):
        t = tray()
        return (abs(o.pos[0] - t.pos[0]) < t.size[0] / 2 - 0.01 and
                abs(o.pos[1] - t.pos[1]) < t.size[1] / 2 - 0.01)

    def stacked():
        b = bowls()
        return len(b) >= 2 and d2(b[0].pos, b[1].pos) < 0.03 ** 2

    def done():
        return stacked() and all(in_tray(o) for o in bowls())

    def to_tray(k):
        for i in range(4):
            o = get(k)
            if in_tray(o):
                return True
            try:
                robot.grasp(o)
                t = tray()
                if i % 2 == 0:
                    robot.place_on(t)
                else:
                    robot.place_at(t.pos[0], t.pos[1])
                st[k] = min(bowls(), key=lambda b: d2(b.pos, t.pos)).pos
            except PrimitiveError:
                pass
        return in_tray(get(k))

    def stack():
        for _ in range(4):
            if stacked():
                return True
            try:
                robot.grasp(get("R"))
                l = get("L")
                robot.place_on(l)
                st["R"] = l.pos
            except PrimitiveError:
                pass
        return stacked()

    for _ in range(2):
        if done():
            break
        if to_tray("L"):
            stack()
        else:
            stack()
            to_tray("L")
