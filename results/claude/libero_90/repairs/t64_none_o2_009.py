def program(robot):
    def bowls():
        return [o for o in robot.objects() if o.category == "bowl"]

    def tray():
        return next(o for o in robot.objects() if o.category == "tray")

    def d2(a, p):
        return (a.pos[0] - p[0]) ** 2 + (a.pos[1] - p[1]) ** 2

    def in_tray(o):
        t = tray()
        return (abs(o.pos[0] - t.pos[0]) < t.size[0] / 2 + 0.02
                and abs(o.pos[1] - t.pos[1]) < t.size[1] / 2 + 0.02)

    def pick(obj):
        for _ in range(3):
            try:
                robot.grasp(obj)
                return True
            except PrimitiveError:
                pass
        return False

    bs = sorted(bowls(), key=lambda o: o.pos[1])
    track = {"L": bs[-1].pos, "R": bs[0].pos}

    def pair():
        a, b = bowls()[:2]
        if d2(a, b.pos) < 0.05 ** 2 and abs(a.pos[2] - b.pos[2]) > 0.003:
            return (a, b) if a.pos[2] < b.pos[2] else (b, a)
        s1 = d2(a, track["L"]) + d2(b, track["R"])
        s2 = d2(b, track["L"]) + d2(a, track["R"])
        return (a, b) if s1 <= s2 else (b, a)

    def update():
        L, R = pair()
        track["L"], track["R"] = L.pos, R.pos

    def done():
        L, R = pair()
        return (in_tray(L) and in_tray(R) and d2(R, L.pos) < 0.05 ** 2
                and R.pos[2] >= L.pos[2] - 0.002)

    # Step -1: clear clutter (non-bowl objects) that crowds either bowl.
    for o in list(robot.objects()):
        if o.category in ("bowl", "tray"):
            continue
        for b in bowls():
            dx, dy = o.pos[0] - b.pos[0], o.pos[1] - b.pos[1]
            dist = math.hypot(dx, dy)
            gap = max(b.size[0], b.size[1]) / 2 + max(o.size[0], o.size[1]) / 2 + 0.04
            if 1e-6 < dist < gap and not in_tray(b):
                k = (gap + 0.1) / dist
                if pick(o):
                    robot.place_at(b.pos[0] + dx * k, b.pos[1] + dy * k)
                break

    # Step 0: if the bowls are crowded together, move the right bowl away.
    L, R = pair()
    dx, dy = R.pos[0] - L.pos[0], R.pos[1] - L.pos[1]
    dist = math.hypot(dx, dy)
    if 0.05 < dist < 0.16 and not in_tray(L) and not in_tray(R):
        k = 0.2 / dist
        if pick(R):
            robot.place_at(L.pos[0] + dx * k, L.pos[1] + dy * k)
            update()

    # Step 1: put the left bowl in the tray.
    for i in range(4):
        L, R = pair()
        if in_tray(L):
            break
        if not pick(L):
            continue
        if i % 2 == 0:
            robot.place_on(tray())
        else:
            t = tray()
            robot.place_at(t.pos[0], t.pos[1])
        update()

    # Step 2: stack the right bowl on the left bowl.
    for i in range(4):
        if done():
            return
        L, R = pair()
        if not pick(R):
            continue
        if i < 2:
            robot.place_on(L)
        else:
            robot.place_at(L.pos[0], L.pos[1])
        update()

    # Fallback: carry the stack into the tray.
    for i in range(3):
        if done():
            return
        L, R = pair()
        if not pick(L):
            continue
        if i == 0:
            robot.place_on(tray())
        else:
            t = tray()
            robot.place_at(t.pos[0], t.pos[1])
        update()
