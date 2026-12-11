def program(robot):
    objects = robot.objects()
    bowls = [obj for obj in objects if obj.category == "bowl"]
    left = max(bowls, key=lambda obj: obj.pos[1])
    right_pos = min(bowls, key=lambda obj: obj.pos[1]).pos
    tray = next(obj for obj in objects if obj.category == "tray")

    robot.grasp(left)
    robot.place_on(tray)

    bowls = [obj for obj in robot.objects() if obj.category == "bowl"]
    right = min(bowls, key=lambda obj: sum((obj.pos[i] - right_pos[i]) ** 2 for i in range(3)))
    left = min(
        (obj for obj in bowls if obj is not right),
        key=lambda obj: (obj.pos[0] - tray.pos[0]) ** 2 + (obj.pos[1] - tray.pos[1]) ** 2,
    )
    robot.grasp(right)
    robot.place_on(left)
