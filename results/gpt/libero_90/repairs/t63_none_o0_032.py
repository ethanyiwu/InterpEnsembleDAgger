def program(robot):
    objects = robot.objects()
    bowls = sorted(
        (obj for obj in objects if obj.category == "bowl"),
        key=lambda obj: obj.pos[1],
    )
    tray = next(obj for obj in objects if obj.category == "tray")
    stationary_positions = [bowl.pos for bowl in bowls[1:]]

    robot.grasp(bowls[0])
    robot.place_on(tray)

    remaining = [obj for obj in robot.objects() if obj.category == "bowl"]
    for pos in stationary_positions:
        left = min(remaining, key=lambda obj: math.dist(obj.pos, pos))
        remaining.remove(left)

    robot.grasp(left)
    robot.place_on(remaining[0])
