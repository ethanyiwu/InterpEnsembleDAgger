def program(robot):
    import math

    objects = robot.objects()
    tray = next(obj for obj in objects if obj.category == "tray")
    bowls = sorted(
        (obj for obj in objects if obj.category == "bowl"),
        key=lambda bowl: bowl.pos[1],
    )
    stationary = [tuple(bowl.pos) for bowl in bowls[1:]]

    robot.grasp(bowls[0])
    robot.place_on(tray)

    bowls = [obj for obj in robot.objects() if obj.category == "bowl"]
    left = min(bowls, key=lambda bowl: math.dist(bowl.pos, stationary[-1]))
    right = max(
        (bowl for bowl in bowls if bowl is not left),
        key=lambda bowl: (
            min(math.dist(bowl.pos, pos) for pos in stationary),
            -math.dist(bowl.pos[:2], tray.pos[:2]),
        ),
    )
    robot.grasp(left)
    robot.place_on(right)
