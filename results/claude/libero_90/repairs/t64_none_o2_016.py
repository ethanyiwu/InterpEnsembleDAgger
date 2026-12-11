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

    def clearance(x, y, o, other):
        return max(abs(x - other.pos[0]) - (o.size[0] + other.size[0]) / 2,
                   abs(y - other.pos[1]) - (o.size[1] + other.size[1]) / 2)

    def free_spot(o):
        others = [x for x in robot.objects() if x.pos != o.pos]
        best, best_c = None, -1e9
        for r in (0.15, 0.2, 0.25, 0.3):
            for k in range(16):
                a = 2 * math.pi * k / 16
                x, y = o.pos[0] + r * math.cos(a), o.pos[1] + r * math.sin(a)
                c = min([clearance(x, y, o, q) for q in others] or [1.0])
                if c >= 0.05:
                    return x, y
                if c > best_c:
                    best, best_c = (x, y), c
        return best

    def moved(before):
        for o in robot.objects():
            if min((o.pos[0] - p[0]) ** 2 + (o.pos[1] - p[1]) ** 2
                   + (o.pos[2] - p[2]) ** 2 for p in before) > 0.01 ** 2:
                return True
        return False

    def try_grasp(obj):
        before = [o.pos for o in robot.objects()]
        try:
            robot.grasp(obj)
        except PrimitiveError:
            return False
        return moved(before)

    def clear_near(obj):
        near = [o for o in robot.objects()
                if o.category not in ("bowl", "tray")
                and math.sqrt(d2(o, obj.pos)) < 0.25]
        if not near:
            return False
        o = min(near, key=lambda q: d2(q, obj.pos))
        for _ in range(3):
            if try_grasp(o):
                robot.place_at(*free_spot(o))
                return True
        return False

    def pick(obj):
        p0 = obj.pos
        cleared = False
        for k in range(6):
            cur = min([o for o in robot.objects() if o.category == obj.category],
                      key=lambda o: d2(o, p0) + (o.pos[2] - p0[2]) ** 2)
            if try_grasp(cur):
                return True
            if not cleared and k >= 1:
                clear_near(cur)
                cleared = True
        return False

    # Clear clutter crowding either bowl or the tray.
    for o in list(robot.objects()):
        if o.category in ("bowl", "tray"):
            continue
        for b in bowls() + [tray()]:
            if b.category == "bowl" and in_tray(b):
                continue
            if clearance(o.pos[0], o.pos[1], o, b) < 0.04:
                for _ in range(3):
                    if try_grasp(o):
                        robot.place_at(*free_spot(o))
                        break
                break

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

    def to_tray(i):
        t = tray()
        if i % 2 == 0:
            robot.place_on(t)
        else:
            robot.place_at(t.pos[0], t.pos[1])
        update()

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

    def attempt(i):
        L, R = pair()
        if not in_tray(L):
            if stacked():
                if pick(L):
                    to_tray(i)
                    if done():
                        return
                else:
                    L, R = pair()
                    if pick(R):
                        robot.place_at(R.pos[0], R.pos[1] - 0.2)
                        update()
                    else:
                        return
            L, R = pair()
            if not in_tray(L):
                if pick(L):
                    to_tray(i)
                elif not stacked() and pick(R):
                    # Left bowl not graspable from here: stack first, then move the stack.
                    L, R = pair()
                    robot.place_on(L)
                    update()
                    L, R = pair()
                    if pick(L):
                        to_tray(i)
        L, R = pair()
        if in_tray(L) and not done():
            if pick(R):
                L, R = pair()
                robot.place_on(L)
                update()

    for i in range(4):
        if done():
            return
        attempt(i)
