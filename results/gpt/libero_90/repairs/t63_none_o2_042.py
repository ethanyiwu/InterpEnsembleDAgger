def program(robot):
    objects = robot.objects()
    bowls = sorted((obj for obj in objects if obj.category == "bowl"),
                   key=lambda obj: obj.pos[1])
    right, left = bowls[0], bowls[-1]
    tray = next(obj for obj in objects if obj.category == "tray")

    if any(abs(right.pos[i] - tray.pos[i]) + right.size[i] / 2
           > tray.size[i] / 2 for i in (0, 1)):
        stationary_positions = [tuple(obj.pos) for obj in [left] + bowls[1:-1]]
        robot.grasp(right)
        robot.place_on(tray)

        remaining = [obj for obj in robot.objects() if obj.category == "bowl"]
        stationary = []
        for pos in stationary_positions:
            index = min(range(len(remaining)),
                        key=lambda i: math.dist(remaining[i].pos, pos))
            stationary.append(remaining.pop(index))
        left, right = stationary[0], remaining[0]

    robot.grasp(left)
    robot.place_on(right)
