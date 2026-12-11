def program(robot):
    import math

    objects = robot.objects()
    tray = next(obj for obj in objects if obj.category == "tray")
    bowls = sorted((obj for obj in objects if obj.category == "bowl"),
                   key=lambda obj: obj.pos[1])
    right, left = bowls[0], bowls[-1]
    tray_pos = tray.pos

    in_tray = (
        all(abs(right.pos[i] - tray_pos[i]) + right.size[i] / 2
            <= tray.size[i] / 2 for i in (0, 1))
        and right.pos[2] - right.size[2] / 2 >= tray_pos[2] - tray.size[2] / 2
    )

    if not in_tray:
        left_pos = left.pos
        robot.grasp(right)
        robot.place_on(tray)

        bowls = sorted((obj for obj in robot.objects() if obj.category == "bowl"),
                       key=lambda obj: math.dist(obj.pos, left_pos))
        left = bowls[0]
        right = min(bowls[1:],
                    key=lambda obj: (math.dist(obj.pos[:2], tray_pos[:2]), -obj.pos[2]))

    robot.grasp(left)
    robot.place_on(right)
