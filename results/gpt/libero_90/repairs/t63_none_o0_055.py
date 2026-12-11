def program(robot):
    import math

    objects = robot.objects()
    bowls = sorted(
        (obj for obj in objects if obj.category == "bowl"),
        key=lambda obj: obj.pos[1],
    )
    bottom, top = bowls[0], bowls[-1]
    tray = next(obj for obj in objects if obj.category == "tray")
    top_pos = top.pos
    stationary = {obj.pos for obj in bowls[1:]}

    robot.grasp(bottom)
    robot.place_on(tray)

    bowls = [obj for obj in robot.objects() if obj.category == "bowl"]
    top = min(bowls, key=lambda obj: math.dist(obj.pos, top_pos))
    bottom = min(
        (obj for obj in bowls if obj is not top),
        key=lambda obj: (
            obj.pos in stationary,
            math.dist(obj.pos[:2], tray.pos[:2]),
        ),
    )
    robot.grasp(top)
    robot.place_on(bottom)
