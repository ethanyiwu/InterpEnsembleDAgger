def program(robot):
    objects = robot.objects()
    right, *_, left = sorted(
        (o for o in objects if o.category == "bowl"), key=lambda o: o.pos[1]
    )
    right_start = tuple(right.pos)
    tray = next(o for o in objects if o.category == "tray")
    x, y, _ = tray.pos
    dx, dy, _ = tray.size

    robot.grasp(left)
    robot.place_on(tray)

    bowls = [o for o in robot.objects() if o.category == "bowl"]
    right = min(bowls, key=lambda o: math.dist(o.pos, right_start))
    support = min(
        (o for o in bowls if o is not right and o.description == left.description
         and abs(o.pos[0] - x) <= dx / 2 and abs(o.pos[1] - y) <= dy / 2),
        key=lambda o: math.hypot(o.pos[0] - x, o.pos[1] - y),
        default=tray,
    )
    robot.grasp(right)
    robot.place_on(support)
