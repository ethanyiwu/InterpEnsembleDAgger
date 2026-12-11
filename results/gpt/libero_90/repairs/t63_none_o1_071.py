def program(robot):
    import math

    objects = robot.objects()
    tray = next(obj for obj in objects if obj.category == "tray")
    bowls = sorted(
        (obj for obj in objects if obj.category == "bowl"),
        key=lambda bowl: bowl.pos[1],
    )
    right, left = bowls[0], bowls[-1]
    stationary = [tuple(bowl.pos) for bowl in bowls[1:]]

    def in_tray(bowl):
        return all(
            abs(bowl.pos[i] - tray.pos[i]) + bowl.size[i] / 2
            <= tray.size[i] / 2 + 0.002
            for i in (0, 1)
        ) and bowl.pos[2] - bowl.size[2] / 2 >= (
            tray.pos[2] - tray.size[2] / 2 - 0.002
        )

    for attempt in range(3):
        if in_tray(right):
            break
        robot.grasp(right)
        if attempt < 2:
            robot.place_on(tray)
        else:
            robot.place_at(*tray.pos[:2])

        remaining = [obj for obj in robot.objects() if obj.category == "bowl"]
        for pos in stationary:
            index = min(range(len(remaining)), key=lambda i: math.dist(remaining[i].pos, pos))
            left = remaining.pop(index)
        right = remaining[0]

    if not in_tray(right):
        raise RuntimeError("The right bowl did not reach the tray.")

    robot.grasp(left)
    robot.place_on(right)
