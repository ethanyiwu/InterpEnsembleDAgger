def program(robot):
    def bowls():
        return [o for o in robot.objects() if o.category == "bowl"]

    def tray():
        return next(o for o in robot.objects() if o.category == "tray")

    def in_tray(o, t):
        return (abs(o.pos[0] - t.pos[0]) < t.size[0] / 2 + 0.01
                and abs(o.pos[1] - t.pos[1]) < t.size[1] / 2 + 0.01)

    def d(p, q):
        return math.dist(p[:2], q[:2])

    def snap():
        return sorted(tuple(round(c, 3) for c in o.pos) for o in bowls())

    rp = min(bowls(), key=lambda o: o.pos[1]).pos
    mode = 0

    for i in range(16):
        t = tray()
        bs = bowls()
        r = min(bs, key=lambda o: d(o.pos, rp))
        l = next(o for o in bs if o is not r)
        moved_stack = False
        before = snap()
        try:
            if d(r.pos, l.pos) < 0.06:
                if in_tray(l, t) and in_tray(r, t):
                    break
                bottom, top = (r, l) if r.pos[2] <= l.pos[2] else (l, r)
                try:
                    robot.grasp(bottom)
                except PrimitiveError:
                    robot.grasp(top)
                moved_stack = True
                if mode % 2 == 0:
                    robot.place_on(t)
                else:
                    robot.place_at(t.pos[0], t.pos[1])
            else:
                robot.grasp(l)
                if mode % 2 == 0:
                    robot.place_on(r)
                else:
                    robot.place_at(r.pos[0], r.pos[1])
        except PrimitiveError:
            pass
        if all(math.dist(a, b) < 0.005 for a, b in zip(before, snap())):
            mode += 1
        t = tray()
        bs = bowls()
        inside = [o for o in bs if in_tray(o, t)]
        if moved_stack and inside:
            rp = min(inside, key=lambda o: o.pos[2]).pos
        else:
            rp = min(bs, key=lambda o: d(o.pos, rp)).pos
