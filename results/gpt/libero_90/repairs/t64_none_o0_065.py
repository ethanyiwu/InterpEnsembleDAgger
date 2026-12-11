def program(robot):
    objects = robot.objects()
    tray = next(o for o in objects if o.category == "tray")
    bowls = sorted((o for o in objects if o.category == "bowl"), key=lambda o: o.pos[1])
    right, left = bowls[0], bowls[-1]
    right_start, left_start = tuple(right.pos), tuple(left.pos)

    def in_tray(bowl):
        return all(abs(bowl.pos[i] - tray.pos[i]) < tray.size[i] / 2 for i in (0, 1))

    robot.grasp(left)
    robot.place_on(tray)

    bowls = [o for o in robot.objects() if o.category == "bowl"]
    right = min(bowls, key=lambda o: math.dist(o.pos, right_start))
    left = min(
        (o for o in bowls if o is not right),
        key=lambda o: min(math.dist(o.pos, left_start), math.dist(o.pos, tray.pos)),
    )
    robot.grasp(right)
    robot.place_on(left)

    if not in_tray(left):
        robot.grasp(left)
        robot.place_on(tray)
        bowls = [o for o in robot.objects() if o.category == "bowl"]
        base = min(bowls, key=lambda o: math.dist(o.pos[:2], tray.pos[:2]))
        if in_tray(base) and sum(in_tray(o) for o in bowls) == 1:
            top = min((o for o in bowls if o is not base), key=lambda o: math.dist(o.pos, left_start))
            robot.grasp(top)
            robot.place_on(base)
