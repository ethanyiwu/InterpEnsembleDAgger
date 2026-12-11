def program(robot):
    objects = robot.objects()
    right, *middle, left = sorted(
        (o for o in objects if o.category == "bowl"), key=lambda o: o.pos[1]
    )
    tray = next(o for o in objects if o.category == "tray")
    right_pos = tuple(right.pos)
    middle_positions = [tuple(o.pos) for o in middle]

    robot.grasp(left)
    robot.place_on(tray)

    bowls = [o for o in robot.objects() if o.category == "bowl"]
    right = min(bowls, key=lambda o: math.dist(o.pos, right_pos))
    bowls.remove(right)
    for pos in middle_positions:
        bowls.remove(min(bowls, key=lambda o: math.dist(o.pos, pos)))

    robot.grasp(right)
    robot.place_on(bowls[0])
