def program(robot):
    objects = robot.objects()
    bowls = sorted((obj for obj in objects if obj.category == "bowl"),
                   key=lambda obj: obj.pos[1])
    right, left = bowls[0], bowls[-1]
    tray = next(obj for obj in objects if obj.category == "tray")
    right_pos = tuple(right.pos)
    other_positions = {tuple(obj.pos) for obj in bowls[1:-1]}
    tray_x, tray_y, _ = tray.pos

    robot.grasp(left)
    robot.place_on(tray)

    bowls = [obj for obj in robot.objects() if obj.category == "bowl"]
    right = min(bowls, key=lambda obj: sum(
        (a - b) ** 2 for a, b in zip(obj.pos, right_pos)
    ))
    left = min((obj for obj in bowls if obj is not right), key=lambda obj: (
        tuple(obj.pos) in other_positions,
        (obj.pos[0] - tray_x) ** 2 + (obj.pos[1] - tray_y) ** 2,
    ))

    robot.grasp(right)
    robot.place_on(left)
