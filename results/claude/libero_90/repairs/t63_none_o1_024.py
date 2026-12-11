def program(robot):
    def scene():
        objs = robot.objects()
        return [o for o in objs if o.category == "bowl"], next(o for o in objs if o.category == "tray")

    def dist(a, p):
        return math.hypot(a.pos[0] - p[0], a.pos[1] - p[1])

    def in_tray(o, t):
        return (abs(o.pos[0] - t.pos[0]) < t.size[0] / 2 + 0.01 and
                abs(o.pos[1] - t.pos[1]) < t.size[1] / 2 + 0.01)

    def stack_of(bs):
        best = None
        for a in bs:
            for b in bs:
                if a is not b and dist(a, b.pos) < 0.07 and a.pos[2] > b.pos[2] + 0.002:
                    if best is None or a.pos[2] - b.pos[2] > best[0].pos[2] - best[1].pos[2]:
                        best = (a, b)
        return best

    def done():
        bs, t = scene()
        s = stack_of(bs)
        return bool(s) and all(in_tray(o, t) for o in s)

    bowls, tray = scene()
    if len(bowls) < 2:
        return
    st = {"l": max(bowls, key=lambda o: o.pos[1]).pos,
          "r": min(bowls, key=lambda o: o.pos[1]).pos}

    def locate():
        bs, t = scene()
        s = stack_of(bs)
        if s:
            l, r = s
        else:
            l = min(bs, key=lambda o: dist(o, st["l"]))
            r = min([o for o in bs if o is not l], key=lambda o: dist(o, st["r"]))
        st["l"], st["r"] = l.pos, r.pos
        return l, r, t, bool(s)

    def release(home):
        # Never leave an object stuck in the gripper after a failed place.
        gx, gy, _ = robot.gripper_pos()
        for x, y in [(home[0], home[1]), (gx, gy), (home[0] + 0.05, home[1]), (home[0] - 0.05, home[1])]:
            try:
                robot.place_at(x, y)
                return
            except Exception:
                pass

    def move(obj, target, k, is_tray):
        home = obj.pos
        try:
            robot.grasp(obj)
        except Exception:
            return
        try:
            if is_tray:
                offs = [None, (0, 0), (0.05, 0), (-0.05, 0), (0.08, 0), (-0.08, 0)]
            else:
                offs = [None, (0, 0)]
            o = offs[k % len(offs)]
            if o is None:
                robot.place_on(target)
            else:
                robot.place_at(target.pos[0] + o[0], target.pos[1] + o[1])
        except Exception:
            release(home)

    cnt = {}
    for _ in range(16):
        if done():
            return
        l, r, t, stacked = locate()
        if stacked:
            phase = "carry"
        elif in_tray(r, t):
            phase = "stack"
        elif cnt.get("tray", 0) < 3:
            phase = "tray"
        else:
            phase = "stack"
        k = cnt.get(phase, 0)
        cnt[phase] = k + 1
        if phase == "stack":
            move(l, r, k, False)
        else:
            move(r, t, k, True)
