def program(robot):
    objects = robot.objects()
    bowls = sorted(
        (obj for obj in objects if obj.category == "bowl"),
        key=lambda obj: obj.pos[1],
    )
    right, left = bowls[0], bowls[-1]
    tray = next(obj for obj in objects if obj.category == "tray")
    other_bowl_positions = {bowl.pos for bowl in bowls[1:]}

    robot.grasp(right)
    robot.place_on(tray)

    x, y, _ = tray.pos
    right = min(
        (obj for obj in robot.objects() if obj.category == "bowl"),
        key=lambda obj: (
            obj.pos in other_bowl_positions,
            (obj.pos[0] - x) ** 2 + (obj.pos[1] - y) ** 2,
        ),
    )
    robot.grasp(left)
    robot.place_on(right)
