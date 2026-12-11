def program(robot):
    import math

    objects = robot.objects()
    tray = next(obj for obj in objects if obj.category == "tray")

    def get_bowls():
        return [obj for obj in robot.objects() if obj.category == "bowl"]

    def in_tray(bowl):
        return all(
            abs(bowl.pos[i] - tray.pos[i]) <= tray.size[i] / 2
            for i in (0, 1)
        )

    bowls = sorted(
        (obj for obj in objects if obj.category == "bowl"),
        key=lambda obj: obj.pos[1],
    )
    right = bowls[0]
    stationary = [bowl.pos for bowl in bowls[1:]]
    robot.grasp(right)
    robot.place_on(tray)

    bowls = get_bowls()
    right = max(bowls, key=lambda bowl: (
        min(math.dist(bowl.pos, pos) for pos in stationary),
        -math.dist(bowl.pos[:2], tray.pos[:2]),
    ))
    left = min(
        (bowl for bowl in bowls if bowl is not right),
        key=lambda bowl: math.dist(bowl.pos, stationary[-1]),
    )
    right_pos = right.pos
    robot.grasp(left)
    robot.place_on(right)

    if not in_tray(right):
        right = min(get_bowls(), key=lambda bowl: math.dist(bowl.pos, right_pos))
        robot.grasp(right)
        robot.place_on(tray)

        bowls = get_bowls()
        landed = sorted((bowl for bowl in bowls if in_tray(bowl)), key=lambda b: b.pos[2])
        if len(landed) == 1:
            left = min(
                (bowl for bowl in bowls if bowl is not landed[0]),
                key=lambda bowl: math.dist(bowl.pos, right_pos),
            )
            robot.grasp(left)
            robot.place_on(landed[0])
