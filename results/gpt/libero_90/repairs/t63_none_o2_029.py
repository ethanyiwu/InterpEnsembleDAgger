def program(robot):
    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    right, left = bowls[0], bowls[-1]
    tray = next(o for o in objects if o.category == "tray")
    left_pos = left.pos

    for place, args in ((robot.place_on, (tray,)),
                        (robot.place_at, tray.pos[:2])):
        if all(abs(right.pos[i] - tray.pos[i]) <= tray.size[i] / 2
               for i in (0, 1)):
            break

        robot.grasp(right)
        place(*args)

        bowls = [o for o in robot.objects() if o.category == "bowl"]
        left = min(bowls, key=lambda o: math.dist(o.pos, left_pos))
        right = min((o for o in bowls if o is not left),
                    key=lambda o: math.dist(o.pos[:2], tray.pos[:2]))

    robot.grasp(left)
    robot.place_on(right)
