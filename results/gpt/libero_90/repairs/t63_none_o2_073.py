def program(robot):
    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    right, left = bowls[0], bowls[-1]
    tray = next(o for o in objects if o.category == "tray")

    in_tray = all(
        abs(right.pos[i] - tray.pos[i]) + max(left.size[i], right.size[i]) / 2
        <= tray.size[i] / 2 for i in (0, 1)
    ) and (
        tray.pos[2] - tray.size[2] / 2 <= right.pos[2]
        <= tray.pos[2] + (tray.size[2] + right.size[2]) / 2
    )

    if not in_tray:
        other_positions = [o.pos for o in bowls[1:]]
        robot.grasp(right)
        robot.place_on(tray)
        bowls = [o for o in robot.objects() if o.category == "bowl"]
        right = max(bowls, key=lambda o: min(
            math.dist(o.pos, pos) for pos in other_positions
        ))
        left = min((o for o in bowls if o is not right),
                   key=lambda o: math.dist(o.pos, other_positions[-1]))

    robot.grasp(left)
    robot.place_on(right)
