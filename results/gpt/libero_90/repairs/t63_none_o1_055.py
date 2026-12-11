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
    left_pos = left.pos

    def bowl_at_tray():
        return min(
            (obj for obj in robot.objects()
             if obj.category == "bowl" and obj.pos not in (left_pos, left.pos)),
            key=lambda obj: (obj.pos[0] - x) ** 2 + (obj.pos[1] - y) ** 2,
        )

    move_right = not (abs(rx - x) + rw / 2 <= dx / 2
                      and abs(ry - y) + rd / 2 <= dy / 2
                      and rz - rh / 2 >= z - dz / 2)
    if move_right:
        robot.grasp(right)
        robot.place_on(tray)
        right = bowl_at_tray()

    robot.grasp(left)
    if move_right and right.pos == (rx, ry, rz):
        right = bowl_at_tray()
    robot.place_on(right)
