def program(robot):
    objects = robot.objects()
    bowls = sorted(
        (obj for obj in objects if obj.category == "bowl"),
        key=lambda obj: obj.pos[1],
    )
    right, left = bowls[0], bowls[-1]
    tray = next(obj for obj in objects if obj.category == "tray")
    right_pos = tuple(right.pos)

    robot.grasp(left)
    robot.place_on(tray)

    bowls = [obj for obj in robot.objects() if obj.category == "bowl"]
    right = min(bowls, key=lambda obj: math.dist(obj.pos, right_pos))
    left = min(
        (obj for obj in bowls if obj is not right),
        key=lambda obj: math.dist(obj.pos, tray.pos),
    )
    robot.grasp(right)
    robot.place_on(left)
