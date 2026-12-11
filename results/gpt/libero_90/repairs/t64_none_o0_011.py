def program(robot):
    objects = robot.objects()
    bowls = sorted(
        (obj for obj in objects if obj.category == "bowl"),
        key=lambda obj: obj.pos[1],
    )
    right_pos = tuple(bowls[0].pos)
    tray = next(obj for obj in objects if obj.category == "tray")

    robot.grasp(bowls[-1])
    robot.place_on(tray)

    bowls = sorted(
        (obj for obj in robot.objects() if obj.category == "bowl"),
        key=lambda obj: math.dist(obj.pos, right_pos),
    )
    left = min(bowls[1:], key=lambda obj: math.dist(obj.pos[:2], tray.pos[:2]))
    robot.grasp(bowls[0])
    robot.place_on(left)
