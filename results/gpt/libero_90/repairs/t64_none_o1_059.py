def program(robot):
    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    right, left = bowls[0], bowls[-1]
    tray = next(o for o in objects if o.category == "tray")
    x, y, _ = tray.pos
    stationary = {tuple(o.pos) for o in bowls[:-1]}

    def find_left():
        return min((o for o in robot.objects() if o.category == "bowl"),
                   key=lambda o: (tuple(o.pos) in stationary,
                                  (o.pos[0] - x)**2 + (o.pos[1] - y)**2))

    robot.grasp(left)
    robot.place_on(tray)
    left = find_left()
    if (abs(left.pos[0] - x) > tray.size[0] / 2
            or abs(left.pos[1] - y) > tray.size[1] / 2):
        robot.grasp(left)
        robot.place_at(x, y)
        left = find_left()

    robot.grasp(right)
    robot.place_on(left)
