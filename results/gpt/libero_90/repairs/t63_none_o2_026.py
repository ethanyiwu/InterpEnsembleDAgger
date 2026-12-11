def program(robot):
    objects = robot.objects()
    right, *_, left = sorted(
        (o for o in objects if o.category == "bowl"), key=lambda o: o.pos[1]
    )
    tray = next(o for o in objects if o.category == "tray")

    def in_tray(bowl):
        return all(abs(p - t) <= d / 2
                   for p, t, d in zip(bowl.pos[:2], tray.pos, tray.size))

    if not in_tray(right):
        left_pos = left.pos
        robot.grasp(right)
        robot.place_on(tray)

        bowls = [o for o in robot.objects() if o.category == "bowl"]
        left = min(bowls, key=lambda o: math.dist(o.pos, left_pos))
        right = min((o for o in bowls if o is not left),
                    key=lambda o: math.dist(o.pos[:2], tray.pos[:2]))

        if not in_tray(right):
            x, y, z = tray.pos

            class BowlTarget:
                category = right.category
                description = right.description
                size = right.size
                pos = (x, y, z + (tray.size[2] + size[2]) / 2)

            right = BowlTarget()

    robot.grasp(left)
    robot.place_on(right)
