def program(robot):
    objects = robot.objects()
    tray = next(obj for obj in objects if obj.category == "tray")
    bowls = sorted((obj for obj in objects if obj.category == "bowl"),
                   key=lambda obj: obj.pos[1])
    right, left = bowls[0], bowls[-1]

    robot.grasp(left)
    robot.place_on(right)

    x, y, z = tray.pos
    dx, dy, dz = tray.size
    bx, by, bz = right.pos
    if abs(bx - x) > dx / 2 or abs(by - y) > dy / 2 or bz < z - dz / 2:
        robot.grasp(right)
        robot.place_on(tray)
