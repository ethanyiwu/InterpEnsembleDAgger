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

    def free_spot(o, away=None, radii=(0.15, 0.2, 0.25, 0.3)):
        others = [x for x in robot.objects() if x.pos != o.pos]
        best, best_k = None, None
        for r in radii:
            for k in range(16):
                a = 2 * math.pi * k / 16
                x, y = o.pos[0] + r * math.cos(a), o.pos[1] + r * math.sin(a)
                c = min([clearance(x, y, o, q) for q in others] or [1.0])
                if c >= 0.05 and away is None:
                    return x, y
                far = (x - away[0]) ** 2 + (y - away[1]) ** 2 if away else 0
                key = (c >= 0.05, far, c)
                if best_k is None or key > best_k:
                    best, best_k = (x, y), key
        return best

    def do(f, *a):
        try:
            f(*a)
            return True
        except PrimitiveError:
            return False

    def try_grasp(obj):
        return do(robot.grasp, obj)

    cleared_at = []

    def clear_near(obj):
        near = [o for o in robot.objects()
                if o.category not in ("bowl", "tray")
                and math.sqrt(d2(o, obj.pos)) < 0.4]
        if not near:
            return False
        o = min(near, key=lambda q: d2(q, obj.pos))
        for _ in range(3):
            if try_grasp(o):
                do(robot.place_at, *free_spot(o, obj.pos, (0.15, 0.2)))
                return True
        return False

    picked_from = []

    def pick(obj):
        p0 = obj.pos
        if any(d2(obj, p) < 0.01 ** 2 for p in picked_from) and \
                not any(d2(obj, p) < 0.01 ** 2 for p in cleared_at):
            clear_near(obj)
            cleared_at.append(p0)
        cleared = False
        for k in range(6):
            cur = min(bowls(), key=lambda o: d2(o, p0) + (o.pos[2] - p0[2]) ** 2)
            if try_grasp(cur):
                picked_from.append(cur.pos)
                return True
            if not cleared and k >= 1:
                clear_near(cur)
                cleared = True
        return False

    for o in list(robot.objects()):
        if o.category in ("bowl", "tray"):
            continue
        for b in bowls() + [tray()]:
            if b.category == "bowl" and in_tray(b):
                continue
            if clearance(o.pos[0], o.pos[1], o, b) < 0.06:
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

    def moved(key):
        other = "R" if key == "L" else "L"
        bb = bowls()
        o = min(bb, key=lambda q: d2(q, track[other]))
        m = next(q for q in bb if q is not o)
        track[other], track[key] = o.pos, m.pos

    def stacked():
        L, R = pair()
        return d2(R, L.pos) < 0.05 ** 2 and R.pos[2] >= L.pos[2] - 0.002

    def done():
        L, R = pair()
        return in_tray(L) and in_tray(R) and stacked()

    def snap():
        return sorted(tuple(round(v, 3) for v in o.pos) for o in bowls())

    fails = 0
    for i in range(10):
        if done():
            return
        before = snap()
        L, R = pair()
        if not in_tray(L):
            if stacked() or (fails >= 1 and math.sqrt(d2(R, L.pos)) < 0.2):
                if pick(R):
                    do(robot.place_at, *free_spot(R, L.pos if fails else None))
                    moved("R")
                L, R = pair()
            if pick(L):
                t = tray()
                if fails >= 2 or not do(robot.place_on, t):
                    do(robot.place_at, t.pos[0], t.pos[1])
                moved("L")
        L, R = pair()
        if in_tray(L) and not stacked():
            if pick(R):
                L, _ = pair()
                if do(robot.place_on, L):
                    track["R"] = L.pos
                else:
                    moved("R")
        if snap() == before:
            fails += 1
