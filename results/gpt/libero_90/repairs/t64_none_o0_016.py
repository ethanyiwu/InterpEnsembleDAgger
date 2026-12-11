def program(robot):
    objects = robot.objects()
    bowls = sorted((obj for obj in objects if obj.category == "bowl"),
                   key=lambda obj: obj.pos[1])
    right_pos = tuple(bowls[0].pos)
    tray = next(obj for obj in objects if obj.category == "tray")
    tx, ty, _ = tray.pos

    robot.grasp(bowls[-1])
    robot.place_on(tray)

    bowls = [obj for obj in robot.objects() if obj.category == "bowl"]
    left = min(bowls, key=lambda obj: (obj.pos[0] - tx) ** 2
                                     + (obj.pos[1] - ty) ** 2)
    right = min((obj for obj in bowls if obj is not left),
                key=lambda obj: sum((a - b) ** 2 for a, b in zip(obj.pos, right_pos)))
    robot.grasp(right)
    robot.place_on(left)
