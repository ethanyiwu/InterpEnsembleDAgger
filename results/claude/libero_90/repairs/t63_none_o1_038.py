def program(robot):
    def bowls():
        return [o for o in robot.objects() if o.category == "bowl"]

    def tray():
        return next(o for o in robot.objects() if o.category == "tray")

    def dxy(p, q):
        return math.hypot(p[0] - q[0], p[1] - q[1])

    def d3(p, q):
        return math.sqrt(sum((a - b) ** 2 for a, b in zip(p, q)))

    def in_tray(o, t):
        return (abs(o.pos[0] - t.pos[0]) < t.size[0] / 2 + 0.01 and
                abs(o.pos[1] - t.pos[1]) < t.size[1] / 2 + 0.01)

    def on(a, b):
        return dxy(a.pos, b.pos) < 0.06 and a.pos[2] > b.pos[2] - 0.002

    def near(p, ex=None):
        return min([o for o in bowls() if o is not ex], key=lambda o: d3(o.pos, p))

    bs = bowls()
    if len(bs) < 2:
        return
    pl = max(bs, key=lambda o: o.pos[1]).pos
    pr = min(bs, key=lambda o: o.pos[1]).pos
    offs = [(0, 0), (0.04, 0), (-0.04, 0), (0, 0.03), (0, -0.03)]
    fr = fl = stuck = fails = 0

    for _ in range(20):
        t = tray()
        r = near(pr)
        l = near(pl, r)
        pl, pr = l.pos, r.pos
        if not in_tray(r, t):
            src, dst = r, t
        elif on(l, r) and in_tray(l, t):
            return
        else:
            src, dst = l, r
        before = [o.pos for o in bowls()]
        try:
            robot.grasp(src)
        except Exception:
            continue
        try:
            if src is r:
                if fr % 2 == 0:
                    robot.place_on(t)
                else:
                    ox, oy = offs[(fr // 2) % len(offs)]
                    robot.place_at(t.pos[0] + ox, t.pos[1] + oy)
                fr += 1
            else:
                if fl % 2 == 0:
                    robot.place_on(r)
                else:
                    robot.place_at(r.pos[0], r.pos[1])
                fl += 1
        except Exception:
            try:
                robot.place_at(dst.pos[0], dst.pos[1])
            except Exception:
                pass
        mv = [o for o in bowls()
              if min(d3(o.pos, q) for q in before) > 0.02]
        if mv:
            p = max(mv, key=lambda o: o.pos[2]).pos
            if src is r:
                pr = p
            else:
                pl = p
            continue
        if src is not r:
            continue
        fails += 1
        if fails >= 3:
            # Observations not reflecting moves: finish open-loop.
            try:
                robot.grasp(r)
                robot.place_on(t)
            except Exception:
                pass
            try:
                robot.grasp(l)
                robot.place_on(r)
            except Exception:
                pass
            return
        # Right bowl did not move: clear nearby clutter, then retry.
        r = near(pr)
        cl = sorted([o for o in robot.objects()
                     if o.category != "tray" and o is not r
                     and dxy(o.pos, r.pos) < 0.2 and not in_tray(o, t)],
                    key=lambda o: dxy(o.pos, r.pos))
        if not cl:
            continue
        o = cl[stuck % len(cl)]
        stuck += 1
        is_l = o.category == "bowl"
        vx, vy = o.pos[0] - r.pos[0], o.pos[1] - r.pos[1]
        n = math.hypot(vx, vy) or 1.0
        before = [b.pos for b in bowls()]
        try:
            robot.grasp(o)
            robot.place_at(o.pos[0] + vx / n * 0.06, o.pos[1] + vy / n * 0.06)
        except Exception:
            continue
        if is_l:
            mv = [b for b in bowls()
                  if min(d3(b.pos, q) for q in before) > 0.02]
            if mv:
                pl = mv[0].pos
