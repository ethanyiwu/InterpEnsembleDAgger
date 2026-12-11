def program(robot):
    def bowls():
        return [o for o in robot.objects() if o.category == "bowl"]

    def d2(p, q):
        return (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2

    bs = bowls()
    r0 = min(bs, key=lambda o: o.pos[1]).pos
    l0 = max(bs, key=lambda o: o.pos[1]).pos
    tray = next(o for o in robot.objects() if o.category == "tray")

    def left():
        return min(bowls(), key=lambda o: d2(o.pos, l0) - d2(o.pos, r0))

    def right():
        return min(bowls(), key=lambda o: d2(o.pos, r0) - d2(o.pos, l0))

    def move(get_obj, get_target, n=3):
        for _ in range(n):
            try:
                robot.grasp(get_obj())
                robot.place_on(get_target())
                return True
            except PrimitiveError:
                pass
        return False

    move(left, lambda: tray)
    move(right, left)
