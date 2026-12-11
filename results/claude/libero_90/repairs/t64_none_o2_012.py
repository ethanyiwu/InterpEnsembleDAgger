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

    init = set(tuple(o.pos) for o in robot.objects())

    def fresh():
        return any(tuple(o.pos) not in init for o in robot.objects())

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

    def stacked():
        L, R = pair()
        return d2(R, L.pos) < 0.05 ** 2 and R.pos[2] >= L.pos[2] - 0.002

    def done():
        L, R = pair()
        return in_tray(L) and in_tray(R) and stacked()

    # Clear clutter crowding either bowl.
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

    # Separate bowls only if they are actually touching.
    L, R = pair()
    dx, dy = R.pos[0] - L.pos[0], R.pos[1] - L.pos[1]
    dist = math.hypot(dx, dy)
    touch = max(L.size[0], L.size[1]) + 0.005
    if 0.05 < dist < touch and not in_tray(L) and not in_tray(R):
        k = 0.2 / dist
        if pick(R):
            robot.place_at(L.pos[0] + dx * k, L.pos[1] + dy * k)
            update()

    def attempt():
        # Left bowl into the tray first (never carry a stack).
        L, R = pair()
        if not in_tray(L):
            if stacked() and not in_tray(R):
                if pick(R):
                    robot.place_at(R.pos[0], R.pos[1] - 0.2)
                    update()
                L, R = pair()
            if pick(L):
                robot.place_on(tray())
                update()
        # Then the right bowl onto the left bowl.
        if not done():
            L, R = pair()
            if pick(R):
                robot.place_on(L)
                update()

    attempt()
    for _ in range(2):
        if not fresh() or done():
            return
        attempt()
