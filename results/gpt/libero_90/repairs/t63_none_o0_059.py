def program(robot):
    objects = robot.objects()
    bowls = sorted(
        (obj for obj in objects if obj.category == "bowl"),
        key=lambda obj: obj.pos[1],
    )
    right, left = bowls[0], bowls[-1]
    left_pos = left.pos
    stationary = [obj.pos for obj in bowls[1:]]
    tray = next(obj for obj in objects if obj.category == "tray")

    robot.grasp(right)
    robot.place_on(tray)

    bowls = [obj for obj in robot.objects() if obj.category == "bowl"]
    right = max(bowls, key=lambda obj: min(math.dist(obj.pos, pos) for pos in stationary))
    left = min(
        (obj for obj in bowls if obj is not right),
        key=lambda obj: math.dist(obj.pos, left_pos),
    )
    robot.grasp(left)
    robot.place_on(right)
