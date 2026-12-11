def program(robot):
    def pick(obj):
        for _ in range(3):
            try:
                robot.grasp(obj)
                return
            except PrimitiveError:
                pass
        robot.grasp(obj)

    def in_tray(o, t):
        return (abs(o.pos[0] - t.pos[0]) < t.size[0] / 2 and
                abs(o.pos[1] - t.pos[1]) < t.size[1] / 2)

    def dist2(a, b):
        return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2

    def stacked(a, b):
        return dist2(a.pos, b.pos) < 0.03 ** 2 and abs(a.pos[2] - b.pos[2]) > 0.005

    first = True
    for _ in range(8):
        objs = robot.objects()
        tray = next(o for o in objs if o.category == "tray")
        bowls = [o for o in objs if o.category == "bowl"]
        inside = [b for b in bowls if in_tray(b, tray)]
        outside = [b for b in bowls if not in_tray(b, tray)]
        if not outside and (len(bowls) < 2 or stacked(bowls[0], bowls[1])):
            break
        if not inside:
            if first:
                src = max(bowls, key=lambda o: o.pos[1])  # left bowl goes in first
            else:
                src = max(bowls, key=lambda o: o.pos[2])
            pick(src)
            robot.place_on(tray)
        elif outside:
            base = min(inside, key=lambda o: o.pos[2])
            src = max(outside, key=lambda o: o.pos[2])
            pick(src)
            robot.place_on(base)
        else:
            base = min(inside, key=lambda o: o.pos[2])
            src = next(o for o in inside if o is not base)
            pick(src)
            robot.place_on(base)
        first = False
