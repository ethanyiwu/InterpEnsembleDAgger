def program(robot):
    objects = robot.objects()
    tray = next(obj for obj in objects if obj.category == "tray")
    bowls = sorted((obj for obj in objects if obj.category == "bowl"),
                   key=lambda obj: obj.pos[1])
    right, left = bowls[0], bowls[-1]
    left_pos = tuple(left.pos)
    right_name = right.description
    stationary = [tuple(b.pos) for b in bowls[1:] if b.description == right_name]

    robot.grasp(right)
    robot.place_on(tray)

    bowls = [obj for obj in robot.objects() if obj.category == "bowl"]
    left = min(bowls, key=lambda b: math.dist(b.pos, left_pos))
    right = max(
        (b for b in bowls if b is not left and b.description == right_name),
        key=lambda b: (
            min((math.dist(b.pos, pos) for pos in stationary), default=0),
            -math.dist(b.pos[:2], tray.pos[:2]),
        ),
    )
    robot.grasp(left)
    robot.place_on(right)
