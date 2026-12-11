def program(robot):
    objects = robot.objects()
    bowls = sorted((obj for obj in objects if obj.category == "bowl"),
                   key=lambda obj: obj.pos[1])
    right, left = bowls[0], bowls[-1]
    tray = next(obj for obj in objects if obj.category == "tray")

    if any(abs(right.pos[i] - tray.pos[i]) + right.size[i] / 2
           > tray.size[i] / 2 for i in (0, 1)):
        stationary = [bowl.pos for bowl in bowls[1:]]
        robot.grasp(right)
        robot.place_on(tray)

        remaining = [obj for obj in robot.objects() if obj.category == "bowl"]
        # Match the untouched bowls, ending with the leftmost bowl.
        for pos in stationary:
            index = min(range(len(remaining)), key=lambda i: sum(
                (a - b) ** 2 for a, b in zip(remaining[i].pos, pos)))
            left = remaining.pop(index)
        right = min(remaining, key=lambda obj: sum(
            (obj.pos[i] - tray.pos[i]) ** 2 for i in (0, 1)))

    robot.grasp(left)
    robot.place_on(right)
