def program(robot):
    objects = robot.objects()
    tray = next(obj for obj in objects if obj.category == "tray")
    bowls = sorted((obj for obj in objects if obj.category == "bowl"),
                   key=lambda obj: obj.pos[1])
    right, left = bowls[0], bowls[-1]

    x, y, z = tray.pos
    dx, dy, dz = tray.size
    rx, ry, rz = right.pos
    rw, rd, rh = right.size
    if not (abs(rx - x) + rw / 2 <= dx / 2
            and abs(ry - y) + rd / 2 <= dy / 2
            and rz - rh / 2 >= z - dz / 2):
        robot.grasp(right)
        robot.place_on(tray)
        right = min(
            (obj for obj in robot.objects()
             if obj.category == "bowl" and obj.pos != left.pos),
            key=lambda obj: (obj.pos[0] - x) ** 2 + (obj.pos[1] - y) ** 2,
        )

    robot.grasp(left)
    robot.place_on(right)
