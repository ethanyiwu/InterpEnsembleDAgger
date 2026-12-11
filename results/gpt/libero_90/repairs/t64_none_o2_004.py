def program(robot):
    objects = robot.objects()
    bowls = sorted(
        (obj for obj in objects if obj.category == "bowl"),
        key=lambda obj: obj.pos[1],
    )
    right_start, left = bowls[0].pos, bowls[-1]
    left_start = left.pos[:2]
    tray = next(obj for obj in objects if obj.category == "tray")
    tray_xy = tray.pos[:2]

    robot.grasp(left)
    robot.place_on(tray)

    bowls = [obj for obj in robot.objects() if obj.category == "bowl"]
    right = min(bowls, key=lambda obj: math.dist(obj.pos, right_start))
    left = min(
        (obj for obj in bowls if obj is not right),
        key=lambda obj: math.dist(obj.pos[:2], tray_xy),
    )
    target = tray if left.pos[:2] == left_start != tray_xy else left
    robot.grasp(right)
    robot.place_on(target)
