def program(robot):
    objects = robot.objects()
    bowls = sorted(
        (obj for obj in objects if obj.category == "bowl"),
        key=lambda obj: obj.pos[1],
    )
    right, left = bowls[0], bowls[-1]
    tray = next(obj for obj in objects if obj.category == "tray")
    stationary = {obj.pos for obj in bowls[:-1]}

    robot.grasp(left)
    robot.place_on(tray)

    base = min(
        (obj for obj in robot.objects() if obj.category == "bowl"),
        key=lambda obj: (
            obj.pos in stationary,
            math.dist(obj.pos[:2], tray.pos[:2]),
        ),
    )
    robot.grasp(right)
    robot.place_on(base)
