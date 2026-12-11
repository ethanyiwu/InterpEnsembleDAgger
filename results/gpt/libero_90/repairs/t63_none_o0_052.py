def program(robot):
    bowls = sorted(
        (obj for obj in robot.objects() if obj.category == "bowl"),
        key=lambda obj: obj.pos[1],
    )
    stationary_positions = [tuple(bowl.pos) for bowl in bowls[1:]]

    robot.grasp(bowls[0])
    robot.place_on(next(obj for obj in robot.objects() if obj.category == "tray"))

    bowls = [obj for obj in robot.objects() if obj.category == "bowl"]
    for pos in stationary_positions:
        index = min(range(len(bowls)), key=lambda i: math.dist(bowls[i].pos, pos))
        left = bowls.pop(index)
    right_pos = tuple(bowls[0].pos)

    robot.grasp(left)
    right = min(
        (obj for obj in robot.objects() if obj.category == "bowl"),
        key=lambda obj: math.dist(obj.pos, right_pos),
    )
    robot.place_on(right)
