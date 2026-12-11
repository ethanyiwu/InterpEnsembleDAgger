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

    for attempt in range(2):
        objects = robot.objects()
        tray = next(obj for obj in objects if obj.category == "tray")
        x, y, _ = tray.pos
        dx, dy, _ = tray.size
        bowls = [obj for obj in objects if obj.category == "bowl"]
        right = min(bowls, key=lambda obj: math.dist(obj.pos, right_pos))
        left = min(
            (obj for obj in bowls if obj is not right),
            key=lambda obj: math.dist(obj.pos[:2], (x, y)),
        )
        if attempt == 0 and (
            abs(left.pos[0] - x) > dx / 2 or abs(left.pos[1] - y) > dy / 2
        ):
            robot.grasp(left)
            robot.place_at(x, y)
            continue
        robot.grasp(right)
        robot.place_on(left)
        break
