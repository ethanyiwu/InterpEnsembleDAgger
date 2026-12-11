def program(robot):
    objects = robot.objects()
    bowls = sorted(
        (obj for obj in objects if obj.category == "bowl"),
        key=lambda obj: obj.pos[1],
    )
    right, left = bowls[0], bowls[-1]
    right_pos = right.pos
    stationary = {obj.pos for obj in bowls[:-1]}
    tray = next(obj for obj in objects if obj.category == "tray")
    tray_xy = tray.pos[:2]

    robot.grasp(left)
    robot.place_on(tray)

    bowls = [obj for obj in robot.objects() if obj.category == "bowl"]
    base_index = min(
        range(len(bowls)),
        key=lambda i: (
            bowls[i].pos in stationary,
            math.dist(bowls[i].pos[:2], tray_xy),
        ),
    )
    base = bowls.pop(base_index)
    right = min(bowls, key=lambda obj: math.dist(obj.pos, right_pos))
    robot.grasp(right)
    robot.place_on(base)
