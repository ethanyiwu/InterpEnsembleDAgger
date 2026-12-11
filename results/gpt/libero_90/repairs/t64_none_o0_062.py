def program(robot):
    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    right, left = bowls[0], bowls[-1]
    right_pos, left_description = tuple(right.pos), left.description
    tray = next(o for o in objects if o.category == "tray")
    x, y, _ = tray.pos

    robot.grasp(left)
    robot.place_on(tray)

    bowls = [o for o in robot.objects() if o.category == "bowl"]
    right = min(bowls, key=lambda o: sum(
        (a - b) ** 2 for a, b in zip(o.pos, right_pos)))
    left = min((o for o in bowls if o is not right
                and o.description == left_description),
               key=lambda o: (o.pos[0] - x) ** 2 + (o.pos[1] - y) ** 2)

    robot.grasp(right)
    robot.place_on(left)
