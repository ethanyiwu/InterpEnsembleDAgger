def program(robot):
    import math

    objects = robot.objects()
    tray = next(o for o in objects if o.category == "tray")
    left, *middle, right = sorted(
        (o for o in objects if o.category == "bowl"),
        key=lambda o: o.pos[1],
        reverse=True,
    )
    left_pos = left.pos
    middle_positions = [b.pos for b in middle]

    robot.grasp(right)
    robot.place_on(tray)

    bowls = [o for o in robot.objects() if o.category == "bowl"]
    left = min(bowls, key=lambda b: math.dist(b.pos, left_pos))
    bowls.remove(left)
    for pos in middle_positions:
        bowls.remove(min(bowls, key=lambda b: math.dist(b.pos, pos)))
    right, = bowls

    robot.grasp(left)
    robot.place_on(right)
