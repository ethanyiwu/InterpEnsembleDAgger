def program(robot):
    objects = robot.objects()
    bowls = sorted((obj for obj in objects if obj.category == "bowl"),
                   key=lambda obj: obj.pos[1])
    right, left = bowls[0], bowls[-1]
    tray = next(obj for obj in objects if obj.category == "tray")

    if any(abs(right.pos[i] - tray.pos[i]) > tray.size[i] / 2 for i in (0, 1)):
        stationary_positions = [bowl.pos for bowl in bowls[1:]]
        robot.grasp(right)
        robot.place_on(tray)

        remaining = [obj for obj in robot.objects() if obj.category == "bowl"]
        # Match stationary bowls in order, ending with the left bowl.
        for pos in stationary_positions:
            index = min(range(len(remaining)),
                        key=lambda i: math.dist(remaining[i].pos, pos))
            left = remaining.pop(index)
        right, = remaining

    robot.grasp(left)
    robot.place_on(right)
