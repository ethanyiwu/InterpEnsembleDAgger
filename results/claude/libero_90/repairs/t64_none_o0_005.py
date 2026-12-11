def program(robot):
    def bowls():
        return [o for o in robot.objects() if o.category == "bowl"]

    def get_tray():
        return next(o for o in robot.objects() if o.category == "tray")

    def pick(obj):
        for _ in range(3):
            try:
                robot.grasp(obj)
                return
            except PrimitiveError:
                pass
        robot.grasp(obj)

    def d3(a, p):
        return sum((a.pos[i] - p[i]) ** 2 for i in range(3))

    def in_tray(o):
        t = get_tray()
        return (abs(o.pos[0] - t.pos[0]) < t.size[0] / 2 and
                abs(o.pos[1] - t.pos[1]) < t.size[1] / 2)

    def split():
        bs = bowls()
        r = min(bs, key=lambda o: d3(o, rp))
        l = max([o for o in bs if o is not r], key=lambda o: d3(o, rp))
        return r, l

    bs = sorted(bowls(), key=lambda o: o.pos[1])
    rp = bs[0].pos

    # Put the left bowl in the tray, verifying it actually landed there.
    for _ in range(3):
        r, l = split()
        if in_tray(l) and not in_tray(r):
            break
        if in_tray(l) and l.pos[2] < r.pos[2]:
            break
        pick(l)
        robot.place_on(get_tray())

    # Stack the right bowl on the left bowl (now in the tray).
    for _ in range(3):
        r, l = split()
        if in_tray(r) and in_tray(l) and abs(r.pos[2] - l.pos[2]) > 0.01:
            break
        pick(r)
        robot.place_on(l)
