def program(robot):
    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    right, left_pos = bowls[0], bowls[-1].pos
    tray = next(o for o in objects if o.category == "tray")

    robot.grasp(right)
    robot.place_on(tray)

    bowls = [o for o in robot.objects() if o.category == "bowl"]
    bowls.sort(key=lambda o: math.dist(o.pos, left_pos))
    left = bowls.pop(0)
    right = min(bowls, key=lambda o: math.dist(o.pos[:2], tray.pos[:2]))

    robot.grasp(left)
    robot.place_on(right)
