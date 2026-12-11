def program(robot):
    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    right, left = bowls[0], bowls[-1]
    right_start, left_start = tuple(right.pos), tuple(left.pos)
    tray = next(o for o in objects if o.category == "tray")

    robot.grasp(right)
    robot.place_on(tray)

    bowls = [o for o in robot.objects() if o.category == "bowl"]
    left = min(bowls, key=lambda o: math.dist(o.pos, left_start))
    base = min((o for o in bowls if o is not left),
               key=lambda o: math.dist(o.pos, tray.pos))
    target = base

    if tuple(base.pos) == right_start and base.pos[:2] != tray.pos[:2]:
        class BowlOnTray:
            pos = (*tray.pos[:2], tray.pos[2] + (tray.size[2] + base.size[2]) / 2)

            def __getattr__(self, name):
                return getattr(base, name)

        target = BowlOnTray()

    robot.grasp(left)
    robot.place_on(target)
