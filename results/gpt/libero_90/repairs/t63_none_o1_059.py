def program(robot):
    import math

    objects = robot.objects()
    tray = next(obj for obj in objects if obj.category == "tray")
    bowls = sorted((obj for obj in objects if obj.category == "bowl"),
                   key=lambda obj: obj.pos[1])
    right, left = bowls[0], bowls[-1]
    left_pos = left.pos

    for use_support in (True, False):
        if (
            all(abs(right.pos[i] - tray.pos[i]) + right.size[i] / 2
                <= tray.size[i] / 2 for i in (0, 1))
            and right.pos[2] - right.size[2] / 2 >= tray.pos[2] - tray.size[2] / 2
        ):
            break

        robot.grasp(right)
        if use_support:
            robot.place_on(tray)
        else:
            robot.place_at(*tray.pos[:2])

        bowls = sorted((obj for obj in robot.objects() if obj.category == "bowl"),
                       key=lambda obj: math.dist(obj.pos, left_pos))
        left = bowls[0]
        right = min(bowls[1:],
                    key=lambda obj: math.dist(obj.pos[:2], tray.pos[:2]))

    robot.grasp(left)
    robot.place_on(right)
