def program(robot):
    bowls = sorted(
        (obj for obj in robot.objects() if obj.category == "bowl"),
        key=lambda obj: obj.pos[1],
    )
    right, *stationary = bowls
    stationary_positions = [tuple(bowl.pos) for bowl in stationary]

    robot.grasp(right)
    tray = next(obj for obj in robot.objects() if obj.category == "tray")
    robot.place_on(tray)

    bowls = [obj for obj in robot.objects() if obj.category == "bowl"]
    for pos in stationary_positions:
        left = min(bowls, key=lambda bowl: math.dist(bowl.pos, pos))
        bowls.remove(left)

    right_pos = tuple(bowls[0].pos)
    robot.grasp(left)
    right_on_tray = min(
        (obj for obj in robot.objects() if obj.category == "bowl"),
        key=lambda obj: math.dist(obj.pos, right_pos),
    )
    robot.place_on(right_on_tray)
