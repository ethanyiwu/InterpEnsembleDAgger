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

    def do(f, *a):
        try:
            f(*a)
            return True
        except PrimitiveError:
            return False

    def try_grasp(obj):
        return do(robot.grasp, obj)

    def clear_near(obj):
        near = [o for o in robot.objects()
                if o.category not in ("bowl", "tray")
                and math.sqrt(d2(o, obj.pos)) < 0.25]
        if not near:
            return False
        o = min(near, key=lambda q: d2(q, obj.pos))
        for _ in range(3):
            if try_grasp(o):
                do(robot.place_at, *free_spot(o))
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
                        do(robot.place_at, *free_spot(o))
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

    def put_in_tray():
        t = tray()
        if not do(robot.place_on, t):
            do(robot.place_at, t.pos[0], t.pos[1])
        update()

    def stack_r_on_l():
        if pick(pair()[1]):
            L, R = pair()
            do(robot.place_on, L)
            update()

    # Separate bowls only if they are actually touching.
    L, R = pair()
    dx, dy = R.pos[0] - L.pos[0], R.pos[1] - L.pos[1]
    dist = math.hypot(dx, dy)
    touch = max(L.size[0], L.size[1]) + 0.005
    if 0.05 < dist < touch and not in_tray(L) and not in_tray(R):
        k = 0.2 / dist
        if pick(R):
            do(robot.place_at, L.pos[0] + dx * k, L.pos[1] + dy * k)
            update()

    carry = True
    for i in range(5):
        if done():
            return
        L, R = pair()
        if not in_tray(L):
            # Stack right bowl on left bowl first, then carry the stack.
            if carry and not stacked():
                stack_r_on_l()
            L, R = pair()
            if pick(L):
                put_in_tray()
            elif stacked():
                # Stack can't be carried: unstack and move bowls one at a time.
                carry = False
                lp = L.pos
                if pick(R):
                    x, y = lp[0], lp[1] - 0.2
                    do(robot.place_at, x, y)
                    track["L"], track["R"] = lp, (x, y, lp[2])
                    L, R = pair()
                    if pick(L):
                        put_in_tray()
        L, R = pair()
        if in_tray(L) and not done():
            stack_r_on_l()
