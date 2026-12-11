def program(robot):
    objects = robot.objects()
    tray = next(obj for obj in objects if obj.category == "tray")
    bowls = sorted((obj for obj in objects if obj.category == "bowl"),
                   key=lambda obj: obj.pos[1])
    right, left = bowls[0], bowls[-1]

    x, y, z = tray.pos
    dx, dy, dz = tray.size
    bx, by, bz = right.pos
    if abs(bx - x) > dx / 2 or abs(by - y) > dy / 2 or bz < z - dz / 2:
        left_pos = left.pos
        robot.grasp(right)
        robot.place_on(tray)

        bowls = [obj for obj in robot.objects() if obj.category == "bowl"]
        left = min(bowls, key=lambda obj: math.dist(obj.pos, left_pos))
        right = min((obj for obj in bowls if obj is not left),
                    key=lambda obj: math.dist(obj.pos[:2], (x, y)))

    robot.grasp(left)
    robot.place_on(right)
