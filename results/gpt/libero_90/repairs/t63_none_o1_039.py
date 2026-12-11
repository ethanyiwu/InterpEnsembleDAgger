def program(robot):
    objects = robot.objects()
    tray = next(obj for obj in objects if obj.category == "tray")
    bowls = sorted((obj for obj in objects if obj.category == "bowl"),
                   key=lambda obj: obj.pos[1])
    right, left = bowls[0], bowls[-1]
    left_pos = tuple(left.pos)
    right_description = right.description

    robot.grasp(right)
    robot.place_on(tray)

    bowls = [obj for obj in robot.objects() if obj.category == "bowl"]
    left = min(bowls, key=lambda obj: math.dist(obj.pos, left_pos))
    right = min(
        (obj for obj in bowls if obj is not left and obj.description == right_description),
        key=lambda obj: math.dist(obj.pos[:2], tray.pos[:2]),
    )
    robot.grasp(left)
    robot.place_on(right)
