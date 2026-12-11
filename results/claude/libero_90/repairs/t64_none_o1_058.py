def program(robot):
    def bowls():
        return [o for o in robot.objects() if o.category == "bowl"]

    def tray():
        return next(o for o in robot.objects() if o.category == "tray")

    def d2(p, q):
        return (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2

    bs = bowls()
    r0 = min(bs, key=lambda o: o.pos[1]).pos
    l0 = max(bs, key=lambda o: o.pos[1]).pos

    def left():
        return min(bowls(), key=lambda o: d2(o.pos, l0) - d2(o.pos, r0))

    def right():
        return min(bowls(), key=lambda o: d2(o.pos, r0) - d2(o.pos, l0))

    def bottom():
        near = [o for o in bowls() if d2(o.pos, l0) < 0.05 ** 2] or [left()]
        return min(near, key=lambda o: o.pos[2])

    def in_tray(o):
        t = tray()
        return (abs(o.pos[0] - t.pos[0]) < t.size[0] / 2
                and abs(o.pos[1] - t.pos[1]) < t.size[1] / 2)

    def move(get_obj, get_target, n=3):
        for _ in range(n):
            try:
                robot.grasp(get_obj())
                robot.place_on(get_target())
                return True
            except PrimitiveError:
                pass
        return False

    move(right, left)
    move(bottom, tray)

    for _ in range(4):
        out = [b for b in bowls() if not in_tray(b)]
        if not out:
            break
        ins = [b for b in bowls() if in_tray(b)]
        move(lambda: out[0], (lambda: ins[0]) if ins else tray, n=1)
