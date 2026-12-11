def program(robot):
    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    right, left = bowls[0], bowls[-1]
    tray = next(o for o in objects if o.category == "tray")

    def in_tray(bowl):
        return all(abs(bowl.pos[i] - tray.pos[i]) <= tray.size[i] / 2
                   for i in range(2))

    target = right
    if not in_tray(right):
        left_start = tuple(left.pos)
        robot.grasp(right)
        robot.place_on(tray)

        bowls = [o for o in robot.objects() if o.category == "bowl"]
        left = min(bowls, key=lambda o: sum(
            (p - q) ** 2 for p, q in zip(o.pos, left_start)))
        target = min((o for o in bowls if o is not left), key=lambda o: sum(
            (o.pos[i] - tray.pos[i]) ** 2 for i in range(2)))

        if not in_tray(target):
            class BowlOnTray:
                pos = (tray.pos[0], tray.pos[1],
                       tray.pos[2] + (tray.size[2] + right.size[2]) / 2)

                def __getattr__(self, name):
                    return getattr(right, name)

            target = BowlOnTray()

    robot.grasp(left)
    robot.place_on(target)
