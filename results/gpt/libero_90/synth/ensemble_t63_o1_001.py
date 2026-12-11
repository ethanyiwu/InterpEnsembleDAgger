def program(robot):
    objects = robot.objects()
    bowls = [obj for obj in objects if obj.category == "bowl"]
    right = min(bowls, key=lambda obj: obj.pos[1])
    left = max(bowls, key=lambda obj: obj.pos[1])
    tray = next(obj for obj in objects if obj.category == "tray")

    robot.grasp(right)
    robot.place_on(tray)
    right = min(
        (obj for obj in robot.objects() if obj.category == "bowl"),
        key=lambda obj: ((obj.pos[0] - tray.pos[0]) ** 2
                         + (obj.pos[1] - tray.pos[1]) ** 2),
    )
    robot.grasp(left)
    robot.place_on(right)
