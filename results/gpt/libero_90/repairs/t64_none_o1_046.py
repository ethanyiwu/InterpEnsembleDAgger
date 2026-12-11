def program(robot):
    objects = robot.objects()
    right, *_, left = sorted(
        (o for o in objects if o.category == "bowl"),
        key=lambda o: o.pos[1],
    )
    tray = next(o for o in objects if o.category == "tray")
    right_xy = right.pos[:2]

    robot.grasp(left)
    robot.place_on(tray)

    bowls = [o for o in robot.objects() if o.category == "bowl"]
    right = min(bowls, key=lambda o: math.dist(o.pos[:2], right_xy))
    left = min(
        (o for o in bowls if o is not right),
        key=lambda o: math.dist(o.pos[:2], tray.pos[:2]),
    )
    robot.grasp(right)
    robot.place_on(left)
