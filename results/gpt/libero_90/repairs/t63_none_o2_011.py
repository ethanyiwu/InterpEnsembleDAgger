def program(robot):
    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    right, left = bowls[0], bowls[-1]
    tray = next(o for o in objects if o.category == "tray")

    def in_tray(bowl):
        return all(abs(bowl.pos[i] - tray.pos[i]) <= tray.size[i] / 2
                   for i in range(2))

    support = right
    if not in_tray(right):
        left_pos = tuple(left.pos)
        robot.grasp(right)
        robot.place_on(tray)

        bowls = [o for o in robot.objects() if o.category == "bowl"]
        left = min(bowls, key=lambda o: sum(
            (a - b) ** 2 for a, b in zip(o.pos, left_pos)))
        support = min(
            (o for o in bowls if o is not left and in_tray(o)),
            key=lambda o: sum((o.pos[i] - tray.pos[i]) ** 2 for i in range(2)),
            default=tray,
        )

    robot.grasp(left)
    robot.place_on(support)
