def program(robot):
    objects = robot.objects()
    tray = next(obj for obj in objects if obj.category == "tray")
    bowls = [obj for obj in objects if obj.category == "bowl"]
    left = max(bowls, key=lambda obj: obj.pos[1])
    right = min(bowls, key=lambda obj: obj.pos[1])

    robot.grasp(left)
    robot.place_on(right)
    robot.grasp(right)
    robot.place_on(tray)

    x, y, _ = tray.pos
    dx, dy, _ = tray.size
    bowls = [obj for obj in robot.objects() if obj.category == "bowl"]
    inside = [
        obj for obj in bowls
        if abs(obj.pos[0] - x) <= dx / 2 and abs(obj.pos[1] - y) <= dy / 2
    ]
    if len(bowls) == 2 and len(inside) == 1:
        bottom = inside[0]
        robot.grasp(next(obj for obj in bowls if obj is not bottom))
        robot.place_on(bottom)
