def program(robot):
    objects = robot.objects()
    right, *_, left = sorted(
        (o for o in objects if o.category == "bowl"),
        key=lambda o: o.pos[1],
    )
    right_pos = right.pos
    left_description = left.description
    tray = next(o for o in objects if o.category == "tray")

    robot.grasp(left)
    robot.place_on(tray)

    bowls = [o for o in robot.objects() if o.category == "bowl"]
    right = min(bowls, key=lambda o: math.dist(o.pos, right_pos))
    left = min(
        (o for o in bowls if o is not right),
        key=lambda o: (
            o.description != left_description,
            math.dist(o.pos[:2], tray.pos[:2]),
        ),
    )
    robot.grasp(right)
    robot.place_on(left)
