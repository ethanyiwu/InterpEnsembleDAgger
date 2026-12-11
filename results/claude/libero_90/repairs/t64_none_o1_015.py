def program(robot):
    def d2(a, b):
        return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2

    def d3(a, b):
        return d2(a, b) + (a[2] - b[2]) ** 2

    def bowls():
        return [o for o in robot.objects() if o.category == "bowl"]

    def tray():
        return next(o for o in robot.objects() if o.category == "tray")

    def in_tray(o):
        t = tray()
        return (abs(o.pos[0] - t.pos[0]) < t.size[0] / 2
                and abs(o.pos[1] - t.pos[1]) < t.size[1] / 2)

    def on(a, b):
        return d2(a.pos, b.pos) < 0.03 ** 2 and a.pos[2] > b.pos[2] + 0.005

    def act(obj, fn, *args):
        try:
            robot.grasp(obj)
            fn(*args)
        except PrimitiveError:
            pass

    def top_of(L, rp):
        others = [o for o in bowls() if d3(o.pos, L.pos) > 1e-6]
        return next((o for o in others if on(o, L)),
                    min(others, key=lambda o: d3(o.pos, rp)))

    bs = sorted(bowls(), key=lambda o: o.pos[1])
    R, L = bs[0], bs[-1]  # right = smallest y, left = largest y

    for i in range(12):
        if on(R, L) and in_tray(L) and in_tray(R):
            return
        lp, rp = tuple(L.pos), tuple(R.pos)
        if in_tray(L) or (i % 4 >= 2 and not on(R, L)):
            # Stack the right bowl onto the left bowl (wherever it is).
            act(R, robot.place_on, L)
            L = min(bowls(), key=lambda o: d3(o.pos, lp))
        else:
            # Move the left bowl (with the right bowl, if stacked) into the tray.
            t = tray()
            if i % 2 == 0:
                act(L, robot.place_on, t)
            else:
                act(L, robot.place_at, t.pos[0], t.pos[1])
            bl = bowls()
            ins = sorted([o for o in bl if in_tray(o) and d3(o.pos, rp) > 1e-6],
                         key=lambda o: o.pos[2])
            if ins:
                L = ins[0]
            else:
                rb = min(bl, key=lambda o: d3(o.pos, rp))
                L = min([o for o in bl if o is not rb],
                        key=lambda o: d3(o.pos, lp))
        R = top_of(L, rp)
