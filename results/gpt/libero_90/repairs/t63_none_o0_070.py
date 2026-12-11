def program(robot):
    objects = robot.objects()
    bowls = sorted(
        (obj for obj in objects if obj.category == "bowl"),
        key=lambda obj: obj.pos[1],
    )
    right, left = bowls[0], bowls[-1]
    tray = next(obj for obj in objects if obj.category == "tray")
    left_pos = tuple(left.pos)
    middle_positions = {tuple(obj.pos) for obj in bowls[1:-1]}
    tray_x, tray_y, _ = tray.pos

    robot.grasp(right)
    robot.place_on(tray)

    left, *bases = sorted(
        (obj for obj in robot.objects() if obj.category == "bowl"),
        key=lambda obj: math.dist(obj.pos, left_pos),
    )
    right = min(bases, key=lambda obj: (
        tuple(obj.pos) in middle_positions,
        math.hypot(obj.pos[0] - tray_x, obj.pos[1] - tray_y),
        -obj.pos[2],
    ))
    robot.grasp(left)
    robot.place_on(right)
