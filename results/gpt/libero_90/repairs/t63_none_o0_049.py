def program(robot):
    objects = robot.objects()
    tray = next(obj for obj in objects if obj.category == "tray")
    bowls = sorted((obj for obj in objects if obj.category == "bowl"),
                   key=lambda obj: obj.pos[1])
    stationary_positions = [bowl.pos for bowl in bowls[1:]]

    robot.grasp(bowls[0])
    robot.place_on(tray)

    remaining = [obj for obj in robot.objects() if obj.category == "bowl"]
    for pos in stationary_positions:
        index = min(range(len(remaining)),
                    key=lambda i: math.dist(remaining[i].pos, pos))
        left = remaining.pop(index)

    robot.grasp(left)
    robot.place_on(remaining[0])
