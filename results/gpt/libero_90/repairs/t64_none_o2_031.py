def program(robot):
    objects = robot.objects()
    bowls = sorted(
        (obj for obj in objects if obj.category == "bowl"),
        key=lambda obj: obj.pos[1],
    )
    right_pos = tuple(bowls[0].pos)
    stationary = {tuple(obj.pos) for obj in bowls[:-1]}
    tray = next(obj for obj in objects if obj.category == "tray")

    robot.grasp(bowls[-1])
    robot.place_on(tray)

    objects = robot.objects()
    tray = next(obj for obj in objects if obj.category == "tray")
    bowls = [obj for obj in objects if obj.category == "bowl"]
    right = min(bowls, key=lambda obj: math.dist(obj.pos, right_pos))
    left = min(
        (obj for obj in bowls if obj is not right),
        key=lambda obj: (
            tuple(obj.pos) in stationary,
            math.dist(obj.pos[:2], tray.pos[:2]),
        ),
    )

    robot.grasp(right)
    robot.place_on(left)
