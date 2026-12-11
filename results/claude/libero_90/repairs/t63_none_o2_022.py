def program(robot):
    def bowls():
        return [o for o in robot.objects() if o.category == "bowl"]

    def tray():
        return next(o for o in robot.objects() if o.category == "tray")

    def in_tray(o, t):
        return (abs(o.pos[0] - t.pos[0]) < t.size[0] / 2 + 0.01
                and abs(o.pos[1] - t.pos[1]) < t.size[1] / 2 + 0.01)

    def pair():
        bs = bowls()
        l = min(bs, key=lambda o: math.dist(o.pos, lp))
        r = next(o for o in bs if o is not l)
        return r, l

    bs = sorted(bowls(), key=lambda o: o.pos[1])
    lp = bs[-1].pos

    for step in range(2):
        for _ in range(3):
            r, l = pair()
            t = tray()
            try:
                if step == 0:
                    if in_tray(r, t):
                        break
                    robot.grasp(r)
                    robot.place_on(t)
                else:
                    robot.grasp(l)
                    robot.place_on(r)
                break
            except PrimitiveError:
                pass
