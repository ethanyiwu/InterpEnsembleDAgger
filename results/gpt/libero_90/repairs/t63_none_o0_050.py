def program(robot):
    objects = robot.objects()
    tray = next(obj for obj in objects if obj.category == "tray")
    right, *stationary = sorted(
        (obj for obj in objects if obj.category == "bowl"),
        key=lambda obj: obj.pos[1],
    )
    stationary_positions = [bowl.pos for bowl in stationary]

    robot.grasp(right)
    robot.place_on(tray)

    bowls = [obj for obj in robot.objects() if obj.category == "bowl"]
    for pos in stationary_positions:
        index = min(range(len(bowls)), key=lambda i: math.dist(bowls[i].pos, pos))
        left = bowls.pop(index)

    right_on_tray, = bowls
    robot.grasp(left)
    robot.place_on(right_on_tray)
