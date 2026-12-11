def program(robot):
    objects = robot.objects()
    bowls = [obj for obj in objects if obj.category == "bowl"]
    left = max(bowls, key=lambda obj: obj.pos[1])
    right_pos = tuple(min(bowls, key=lambda obj: obj.pos[1]).pos)
    tray = next(obj for obj in objects if obj.category == "tray")

    robot.grasp(left)
    robot.place_on(tray)

    for attempt in range(2):
        objects = robot.objects()
        bowls = [obj for obj in objects if obj.category == "bowl"]
        tray = next(obj for obj in objects if obj.category == "tray")
        x, y, _ = tray.pos
        dx, dy, _ = tray.size
        right = min(bowls, key=lambda obj: math.dist(obj.pos, right_pos))
        left = min(
            (obj for obj in bowls if obj is not right),
            key=lambda obj: math.dist(obj.pos[:2], (x, y)),
        )
        if attempt or (abs(left.pos[0] - x) <= dx / 2
                       and abs(left.pos[1] - y) <= dy / 2):
            break
        robot.grasp(left)
        robot.place_at(x, y)

    robot.grasp(right)
    robot.place_on(left)
