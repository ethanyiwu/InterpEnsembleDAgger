def program(robot):
    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    right, left = bowls[0], bowls[-1]
    tray = next(o for o in objects if o.category == "tray")
    left_pos = tuple(left.pos)
    other_positions = {tuple(o.pos) for o in bowls[1:-1]}
    x, y, _ = tray.pos

    robot.grasp(right)
    robot.place_on(tray)

    left, *bases = sorted(
        (o for o in robot.objects() if o.category == "bowl"),
        key=lambda o: math.dist(o.pos, left_pos),
    )
    right = min(bases, key=lambda o: (
        tuple(o.pos) in other_positions,
        math.hypot(o.pos[0] - x, o.pos[1] - y),
        -o.pos[2],
    ))
    robot.grasp(left)
    robot.place_on(right)
