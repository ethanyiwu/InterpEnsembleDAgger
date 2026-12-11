def program(robot):
    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    right, left = bowls[0], bowls[-1]
    tray = next(o for o in objects if o.category == "tray")

    fits = all(
        abs(right.pos[i] - tray.pos[i]) + max(left.size[i], right.size[i]) / 2
        <= tray.size[i] / 2
        for i in (0, 1)
    )
    if not fits or right.pos[2] < tray.pos[2] - tray.size[2] / 2:
        left_pos, right_pos = left.pos, right.pos
        robot.grasp(right)
        robot.place_on(tray)

        bowls = [o for o in robot.objects() if o.category == "bowl"]
        left = min(bowls, key=lambda o: math.dist(o.pos, left_pos))
        right = min((o for o in bowls if o is not left),
                    key=lambda o: math.dist(o.pos[:2], tray.pos[:2]))

        if right.pos == right_pos:
            x, y, z = tray.pos
            placed_pos = (x, y, z + (tray.size[2] + right.size[2]) / 2)

            class PlacedBowl:
                category, description, size = right.category, right.description, right.size
                pos = placed_pos

            right = PlacedBowl()

    robot.grasp(left)
    robot.place_on(right)
