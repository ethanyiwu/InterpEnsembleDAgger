def program(robot):
    objects = robot.objects()
    bowls = sorted(
        (obj for obj in objects if obj.category == "bowl"),
        key=lambda obj: (obj.pos[1], obj.pos[0]),
    )
    right, left_pos = bowls[0], bowls[-1].pos
    tray = next(obj for obj in objects if obj.category == "tray")

    robot.grasp(right)
    robot.place_on(tray)

    bowls = [obj for obj in robot.objects() if obj.category == "bowl"]
    left = min(bowls, key=lambda obj: sum(
        (a - b) ** 2 for a, b in zip(obj.pos, left_pos)
    ))
    right = min(
        (obj for obj in bowls if obj is not left),
        key=lambda obj: sum((obj.pos[i] - tray.pos[i]) ** 2 for i in (0, 1)),
    )
    robot.grasp(left)
    robot.place_on(right)
