def program(robot):
    import math

    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    tray = next(o for o in objects if o.category == "tray")
    x, y, _ = tray.pos
    stationary = [tuple(o.pos) for o in bowls[:-1]]

    def refresh_bowls():
        remaining = [o for o in robot.objects() if o.category == "bowl"]
        matched = []
        for pos in stationary:
            i = min(range(len(remaining)),
                    key=lambda i: math.dist(remaining[i].pos, pos))
            matched.append(remaining.pop(i))
        return matched[0], remaining[0]

    robot.grasp(bowls[-1])
    robot.place_on(tray)
    right, left = refresh_bowls()
    if (abs(left.pos[0] - x) > tray.size[0] / 2
            or abs(left.pos[1] - y) > tray.size[1] / 2):
        robot.grasp(left)
        robot.place_at(x, y)
        right, left = refresh_bowls()

    robot.grasp(right)
    robot.place_on(left)
