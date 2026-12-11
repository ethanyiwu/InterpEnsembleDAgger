def program(robot):
    objects = robot.objects()
    right, *middle, left = sorted(
        (obj for obj in objects if obj.category == "bowl"),
        key=lambda obj: obj.pos[1],
    )
    tray = next(obj for obj in objects if obj.category == "tray")

    if any(
        abs(right.pos[i] - tray.pos[i]) + max(right.size[i], left.size[i]) / 2
        > tray.size[i] / 2
        for i in (0, 1)
    ):
        left_pos = left.pos
        middle_positions = [bowl.pos for bowl in middle]
        robot.grasp(right)
        robot.place_on(tray)

        bowls = [obj for obj in robot.objects() if obj.category == "bowl"]
        left = min(bowls, key=lambda bowl: math.dist(bowl.pos, left_pos))
        bowls = [bowl for bowl in bowls if bowl is not left]
        for pos in middle_positions:
            index = min(range(len(bowls)), key=lambda i: math.dist(bowls[i].pos, pos))
            bowls.pop(index)
        right, = bowls

    robot.grasp(left)
    robot.place_on(right)
