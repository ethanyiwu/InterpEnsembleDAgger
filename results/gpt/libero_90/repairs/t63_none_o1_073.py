def program(robot):
    objects = robot.objects()
    tray = next(obj for obj in objects if obj.category == "tray")
    bowls = sorted(
        (obj for obj in objects if obj.category == "bowl"),
        key=lambda bowl: bowl.pos[1],
    )
    right, left = bowls[0], bowls[-1]

    right_in_tray = all(
        abs(right.pos[i] - tray.pos[i]) + right.size[i] / 2
        <= tray.size[i] / 2 + 0.002
        for i in (0, 1)
    ) and right.pos[2] - right.size[2] / 2 >= (
        tray.pos[2] - tray.size[2] / 2 - 0.002
    )

    if not right_in_tray:
        robot.grasp(right)
        robot.place_on(tray)

        # Match the stationary bowls to find the relocated right bowl.
        remaining = [obj for obj in robot.objects() if obj.category == "bowl"]
        for bowl in bowls[1:]:
            index = min(
                range(len(remaining)),
                key=lambda i: math.dist(remaining[i].pos, bowl.pos),
            )
            left = remaining.pop(index)
        right = remaining[0]

    robot.grasp(left)
    robot.place_on(right)
