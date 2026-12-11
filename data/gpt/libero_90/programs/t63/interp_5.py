def program(robot):
    objects = robot.objects()
    bowls = [o for o in objects if o.category == "bowl"]
    left = max(bowls, key=lambda o: o.pos[1])
    right = min(bowls, key=lambda o: o.pos[1])
    tray = next(o for o in objects if o.category == "tray")

    target = []
    for i in range(2):
        margin = (tray.size[i] - max(left.size[i], right.size[i])) / 2
        target.append(max(tray.pos[i] - margin,
                          min(right.pos[i], tray.pos[i] + margin)))

    robot.grasp(right)
    robot.place_at(*target)
    robot.grasp(left)
    robot.place_on(right)
