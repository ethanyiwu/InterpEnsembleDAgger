def program(robot):
    def scene():
        objs = robot.objects()
        tray = next(o for o in objs if o.category == "tray")
        return tray, [o for o in objs if o.category == "bowl"]

    def dist(a, p):
        return math.hypot(a.pos[0] - p[0], a.pos[1] - p[1])

    def in_tray(o, t):
        return (abs(o.pos[0] - t.pos[0]) < t.size[0] / 2 + 0.01 and
                abs(o.pos[1] - t.pos[1]) < t.size[1] / 2 + 0.01)

    def grasp(o):
        for _ in range(3):
            try:
                robot.grasp(o)
                return True
            except PrimitiveError:
                pass
        return False

    def snap(bs):
        return sorted(tuple(b.pos) for b in bs)

    tray, bowls = scene()
    if not bowls:
        return
    bowls = sorted(bowls, key=lambda o: o.pos[1])
    right, left = bowls[0], bowls[-1]
    right_pos = right.pos

    puts = [
        lambda t: robot.place_on(t),
        lambda t: robot.place_at(t.pos[0], t.pos[1]),
        lambda t: robot.place_at(t.pos[0], t.pos[1] - t.size[1] / 4),
        lambda t: robot.place_at(t.pos[0], t.pos[1] + t.size[1] / 4),
    ]

    # Step 1: left bowl into the tray.
    for put in puts:
        before = snap(scene()[1])
        if not grasp(left):
            break
        put(tray)
        tray, bs = scene()
        if snap(bs) == before or any(in_tray(b, tray) for b in bs):
            break  # stale observations (trust action) or success
        others = [b for b in bs if dist(b, right_pos) > 0.03] or bs
        left = max(others, key=lambda b: dist(b, right_pos))

    if len(bowls) < 2:
        return

    # Step 2: stack right bowl on the left bowl.
    for k in range(4):
        tray, bs = scene()
        inside = [b for b in bs if in_tray(b, tray)]
        base = min(inside, key=lambda b: b.pos[2]) if inside else left
        rest = [b for b in bs if dist(b, base.pos) > 0.03]
        if k > 0 and not rest:
            return
        top = min(rest, key=lambda b: dist(b, right_pos)) if rest else right
        before = snap(bs)
        if not grasp(top):
            continue
        if k % 2 == 0:
            robot.place_on(base)
        else:
            robot.place_at(base.pos[0], base.pos[1])
        _, bs2 = scene()
        if snap(bs2) == before:
            return  # stale observations; trust the action
        if any(dist(b, base.pos) < 0.05 and b.pos[2] > base.pos[2] + 0.005 for b in bs2):
            return
