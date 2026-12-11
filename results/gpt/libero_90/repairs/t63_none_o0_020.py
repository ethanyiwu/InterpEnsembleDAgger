def program(robot):
    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    right, left = bowls[0], bowls[-1]
    left_pos = tuple(left.pos)
    tray = next(o for o in objects if o.category == "tray")
    x, y, _ = tray.pos
    width, depth, _ = tray.size

    def locate_bowls():
        bowls = sorted((o for o in robot.objects() if o.category == "bowl"),
                       key=lambda o: math.dist(o.pos, left_pos))
        return bowls[0], min(bowls[1:], key=lambda o: math.dist(o.pos, tray.pos))

    robot.grasp(right)
    robot.place_on(tray)
    left, right = locate_bowls()

    if abs(right.pos[0] - x) > width / 2 or abs(right.pos[1] - y) > depth / 2:
        robot.grasp(right)
        robot.place_at(x, y)
        left, right = locate_bowls()

    robot.grasp(left)
    robot.place_on(right)
