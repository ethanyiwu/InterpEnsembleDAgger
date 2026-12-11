def program(robot):
    def bowls():
        return [o for o in robot.objects() if o.category == "bowl"]

    def tray():
        return next(o for o in robot.objects() if o.category == "tray")

    def d(p, q):
        return math.dist(p[:2], q[:2])

    def in_tray(o, t):
        return (abs(o.pos[0] - t.pos[0]) < t.size[0] / 2 + 0.01
                and abs(o.pos[1] - t.pos[1]) < t.size[1] / 2 + 0.01)

    b0 = sorted(bowls(), key=lambda o: o.pos[1])
    P = {"L": b0[-1].pos, "R": b0[0].pos}

    def get():
        a, b = bowls()[:2]
        if d(a.pos, b.pos) < 0.06:
            if a.pos[2] < b.pos[2]:
                a, b = b, a
        elif (math.dist(a.pos, P["R"]) + math.dist(b.pos, P["L"])
              < math.dist(a.pos, P["L"]) + math.dist(b.pos, P["R"])):
            a, b = b, a
        return a, b

    def moved(k):
        o = "R" if k == "L" else "L"
        a, b = bowls()[:2]
        if math.dist(a.pos, P[o]) > math.dist(b.pos, P[o]):
            a, b = b, a
        P[o], P[k] = a.pos, b.pos
        L, R = get()
        P["L"], P["R"] = L.pos, R.pos

    def tray_spots(o):
        t = tray()
        hx = max(t.size[0] / 2 - o.size[0] / 2 - 0.01, 0)
        return [(t.pos[0], t.pos[1]), (t.pos[0] + hx, t.pos[1]), (t.pos[0] - hx, t.pos[1])]

    def place(k, dest, spots):
        o = get()[0 if k == "L" else 1]
        old = o.pos
        try:
            robot.grasp(o)
        except PrimitiveError:
            return
        done = False
        for tg in [dest] + spots:
            try:
                if isinstance(tg, tuple):
                    robot.place_at(tg[0], tg[1])
                else:
                    robot.place_on(tg)
                done = True
                break
            except PrimitiveError:
                pass
        if not done:
            for dx, dy in ((0, 0), (0.08, 0), (-0.08, 0), (0, 0.08), (0, -0.08)):
                try:
                    robot.place_at(old[0] + dx, old[1] + dy)
                    break
                except PrimitiveError:
                    pass
        moved(k)

    for _ in range(10):
        L, R = get()
        t = tray()
        stacked = d(L.pos, R.pos) < 0.06 and L.pos[2] > R.pos[2]
        if stacked and in_tray(R, t) and in_tray(L, t):
            return
        if d(L.pos, R.pos) < 0.06 and R.pos[2] > L.pos[2]:
            place("R", tray(), tray_spots(R))
        elif not in_tray(R, t):
            place("R", t, tray_spots(R))
        else:
            place("L", R, [(R.pos[0], R.pos[1])])
