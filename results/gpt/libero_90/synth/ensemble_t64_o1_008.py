def program(robot):
    def bowls():
        return [obj for obj in robot.objects() if obj.category == "bowl"]

    right, left = sorted(bowls(), key=lambda obj: (obj.pos[1], obj.pos[0]))
    tray = next(obj for obj in robot.objects() if obj.category == "tray")
    right_x, right_y = right.pos[:2]

    robot.grasp(right)
    robot.place_on(left)

    base, top = sorted(bowls(), key=lambda obj: obj.pos[2])
    try:
        robot.grasp(base)
    except PrimitiveError:
        robot.grasp(top)
        robot.place_at(right_x, right_y)
        base = min(bowls(), key=lambda obj: sum(
            (obj.pos[i] - left.pos[i]) ** 2 for i in (0, 1)
        ))
        robot.grasp(base)
    robot.place_on(tray)

    lower, upper = sorted(bowls(), key=lambda obj: obj.pos[2])
    if upper.pos[2] > lower.pos[2] and all(
        abs(upper.pos[i] - lower.pos[i]) < lower.size[i] / 4
        and abs(lower.pos[i] - tray.pos[i]) <= tray.size[i] / 2
        for i in (0, 1)
    ):
        return

    base, top = sorted((lower, upper), key=lambda obj: sum(
        (obj.pos[i] - tray.pos[i]) ** 2 for i in (0, 1)
    ))
    robot.grasp(top)
    robot.place_on(base)
