def program(robot):
    objects = robot.objects()
    bowls = sorted(
        (obj for obj in objects if obj.category == "bowl"),
        key=lambda obj: obj.pos[1],
    )
    tray = next(obj for obj in objects if obj.category == "tray")
    right_pos = bowls[0].pos
    other_positions = {obj.pos for obj in bowls[1:-1]}

    robot.grasp(bowls[-1])
    robot.place_on(tray)

    bowls = [obj for obj in robot.objects() if obj.category == "bowl"]
    right = min(bowls, key=lambda obj: math.dist(obj.pos, right_pos))
    left = min(
        (obj for obj in bowls if obj is not right),
        key=lambda obj: (
            obj.pos in other_positions,
            math.dist(obj.pos[:2], tray.pos[:2]),
        ),
    )
    robot.grasp(right)
    robot.place_on(left)
