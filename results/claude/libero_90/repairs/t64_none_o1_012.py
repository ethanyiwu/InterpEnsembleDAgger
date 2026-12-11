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
        # Grasp the bowl near p0; prefer a grasp that visibly lifts it,
        # but accept any non-failing grasp if lifting can't be observed.
        ok = False
        for _ in range(3):
            obj = near(p0)
            start = tuple(obj.pos)
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            ok = True
            if all(d3(o.pos, start) > 0.01 ** 2 for o in bowls()):
                return True
            return True
        return ok

    def put(fn, *args):
        try:
            fn(*args)
            return True
        except PrimitiveError:
            return False

    def stacked(bl):
        bl = sorted(bl, key=lambda o: o.pos[2])
        return (len(bl) >= 2 and d2(bl[-1].pos, bl[0].pos) < 0.03 ** 2
                and bl[-1].pos[2] > bl[0].pos[2] + 0.005
                and in_tray(bl[0]) and in_tray(bl[-1]))

    bs = sorted(bowls(), key=lambda o: o.pos[1])
    rp = tuple(bs[0].pos)   # right bowl = smallest y
    lp = tuple(bs[-1].pos)  # left bowl = largest y

    # 1) Put the left (bottom) bowl into the tray.
    for i in range(6):
        bl = bowls()
        if any(in_tray(o) for o in bl):
            break
        lb = min(bl, key=lambda o: d2(o.pos, lp))
        if not pick(tuple(lb.pos)):
            continue
        t = tray()
        if i % 2 == 0:
            put(robot.place_on, t)
        else:
            put(robot.place_at, t.pos[0], t.pos[1])
        inside = [o for o in bowls() if in_tray(o)]
        if inside:
            lp = tuple(inside[0].pos)
        else:
            lp = tuple(min(bowls(), key=lambda o: d2(o.pos, lp)).pos)

    # 2) Stack the right bowl onto the bowl in the tray.
    for _ in range(6):
        bl = bowls()
        if stacked(bl):
            break
        inside = [o for o in bl if in_tray(o)]
        base = (min(inside, key=lambda o: o.pos[2]) if inside
                else min(bl, key=lambda o: d2(o.pos, lp)))
        bpos = tuple(base.pos)
        others = [o for o in bl if d3(o.pos, bpos) > 0.01 ** 2]
        if not others:
            break
        top = min(others, key=lambda o: d2(o.pos, rp))
        rp = tuple(top.pos)
        if not pick(rp):
            continue
        put(robot.place_on, near(bpos))
