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
    move_stack = (abs(rx - x) + rw / 2 > dx / 2
                  or abs(ry - y) + rd / 2 > dy / 2
                  or rz - rh / 2 < z - dz / 2)

    robot.grasp(left)
    robot.place_on(right)
    if move_stack:
        robot.grasp(right)
        robot.place_on(tray)
