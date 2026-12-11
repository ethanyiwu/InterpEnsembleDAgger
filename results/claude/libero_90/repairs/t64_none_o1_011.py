def program(robot):
    def d2(a, b):
        return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2

    def d3(a, b):
        return d2(a, b) + (a[2] - b[2]) ** 2

    def bowls():
        return [o for o in robot.objects() if o.category == "bowl"]

    def tray():
        return next(o for o in robot.objects() if o.category == "tray")

    def near(p):
        return min(bowls(), key=lambda o: d2(o.pos, p))

    def in_tray(o):
        t = tray()
        return (abs(o.pos[0] - t.pos[0]) < t.size[0] / 2
                and abs(o.pos[1] - t.pos[1]) < t.size[1] / 2)

    def pick(p0):
        # Grasp the bowl near p0 and verify it actually left its spot.
        for _ in range(5):
            obj = near(p0)
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            if all(d3(o.pos, obj.pos) > 0.01 ** 2 for o in bowls()):
                return True
        return False

    def stacked(bl):
        bl = sorted(bl, key=lambda o: o.pos[2])
        return (len(bl) >= 2 and d2(bl[-1].pos, bl[0].pos) < 0.03 ** 2
                and bl[-1].pos[2] > bl[0].pos[2] + 0.005
                and in_tray(bl[0]) and in_tray(bl[-1]))

    bs = sorted(bowls(), key=lambda o: o.pos[1])
    rp = bs[0].pos   # right bowl = smallest y
    lp = bs[-1].pos  # left bowl = largest y

    # 1) Put the left (bottom) bowl into the tray.
    for i in range(6):
        bl = bowls()
        if any(in_tray(o) for o in bl):
            break
        lb = min(bl, key=lambda o: d2(o.pos, lp))
        if not pick(lb.pos):
            continue
        t = tray()
        if i % 2 == 0:
            robot.place_on(t)
        else:
            robot.place_at(t.pos[0], t.pos[1])
        lp = min(bowls(), key=lambda o: d2(o.pos, (t.pos[0], t.pos[1]))).pos \
            if any(in_tray(o) for o in bowls()) else lp

    # 2) Stack the right bowl onto the bowl in the tray.
    for _ in range(6):
        bl = bowls()
        if stacked(bl):
            break
        inside = [o for o in bl if in_tray(o)]
        base = (min(inside, key=lambda o: o.pos[2]) if inside
                else min(bl, key=lambda o: d2(o.pos, lp)))
        others = [o for o in bl if d3(o.pos, base.pos) > 0.01 ** 2]
        if not others:
            break
        top = min(others, key=lambda o: d2(o.pos, rp))
        bpos = base.pos
        if not pick(top.pos):
            continue
        robot.place_on(near(bpos))
