def program(robot):
    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    right_pos = bowls[0].pos
    tray = next(o for o in objects if o.category == "tray")

    robot.grasp(bowls[-1])
    robot.place_on(tray)

    bowls = [o for o in robot.objects() if o.category == "bowl"]
    right_index = min(range(len(bowls)), key=lambda i: sum(
        (a - b) ** 2 for a, b in zip(bowls[i].pos, right_pos)))
    right = bowls.pop(right_index)
    left = min(bowls, key=lambda o: sum(
        (a - b) ** 2 for a, b in zip(o.pos[:2], tray.pos[:2])))

    robot.grasp(right)
    robot.place_on(left)
