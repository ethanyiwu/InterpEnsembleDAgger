def program(robot):
    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    right, left = bowls[0], bowls[-1]
    tray = next(o for o in objects if o.category == "tray")

    robot.grasp(right)
    robot.place_on(left)
    robot.grasp(left)
    robot.place_on(tray)

    bowls = [o for o in robot.objects() if o.category == "bowl"]
    if len(bowls) == 2:
        x, y, _ = tray.pos
        dx, dy, _ = tray.size
        on_tray = [b for b in bowls if abs(b.pos[0] - x) <= dx / 2
                   and abs(b.pos[1] - y) <= dy / 2]
        if len(on_tray) == 1:
            robot.grasp(next(b for b in bowls if b is not on_tray[0]))
            robot.place_on(on_tray[0])
