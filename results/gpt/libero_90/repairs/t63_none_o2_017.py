def program(robot):
    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    right, left = bowls[0], bowls[-1]
    tray = next(o for o in objects if o.category == "tray")

    def in_tray(bowl):
        return all(abs(bowl.pos[i] - tray.pos[i]) <= tray.size[i] / 2
                   for i in range(2))

    right_start = tuple(right.pos)
    robot.grasp(left)
    robot.place_on(right)
    if in_tray(right):
        return

    robot.grasp(right)
    robot.place_on(tray)

    bowls = [o for o in robot.objects() if o.category == "bowl"]
    inside = [o for o in bowls if in_tray(o)]
    if len(inside) == 1:
        left = min((o for o in bowls if o is not inside[0]),
                   key=lambda o: sum((o.pos[i] - right_start[i]) ** 2
                                     for i in range(2)))
        robot.grasp(left)
        robot.place_on(inside[0])
