def program(robot):
    def scene():
        objs = robot.objects()
        return [o for o in objs if o.category == "bowl"], next(o for o in objs if o.category == "tray")

    def d(a, p):
        return math.hypot(a.pos[0] - p[0], a.pos[1] - p[1])

    def in_tray(o, t):
        return abs(o.pos[0] - t.pos[0]) < t.size[0] / 2 + 0.01 and abs(o.pos[1] - t.pos[1]) < t.size[1] / 2 + 0.01

    def stack_of(bowls):
        best = None
        for a in bowls:
            for b in bowls:
                if a is not b and d(a, b.pos) < 0.07 and a.pos[2] > b.pos[2] + 0.002:
                    if best is None or a.pos[2] - b.pos[2] > best[0].pos[2] - best[1].pos[2]:
                        best = (a, b)
        return best

    def done():
        bowls, tray = scene()
        s = stack_of(bowls)
        return bool(s) and all(in_tray(o, tray) for o in s)

    bowls, tray = scene()
    if len(bowls) < 2:
        return
    st = {"l": max(bowls, key=lambda o: o.pos[1]).pos,
          "r": min(bowls, key=lambda o: o.pos[1]).pos}

    def locate():
        bs, t = scene()
        s = stack_of(bs)
        if s:
            return s[0], s[1], t
        l = min(bs, key=lambda o: d(o, st["l"]))
        r = min([o for o in bs if o is not l], key=lambda o: d(o, st["r"]))
        return l, r, t

    def move(obj, target, mode):
        try:
            robot.grasp(obj)
            if mode % 2 == 0:
                robot.place_on(target)
            else:
                robot.place_at(target.pos[0], target.pos[1])
            return True
        except Exception:
            return False

    # 1) Right bowl into the tray.
    for mode in range(4):
        l, r, t = locate()
        if in_tray(r, t) or done():
            break
        move(r, t, mode)
        l2, r2, t2 = locate()
        st["l"], st["r"] = l2.pos, r2.pos

    # 2) Left bowl on top of the right bowl (now in the tray).
    for mode in range(6):
        if done():
            return
        l, r, t = locate()
        if not in_tray(r, t):
            move(r, t, mode)
        else:
            move(l, r, mode)
        l2, r2, t2 = locate()
        st["l"], st["r"] = l2.pos, r2.pos

    # 3) Fallback: stack in place, then carry the stack into the tray.
    for mode in range(4):
        if done():
            return
        bs, t = scene()
        s = stack_of(bs)
        if s:
            move(s[1], t, mode)
        else:
            l, r, t = locate()
            move(l, r, mode)
