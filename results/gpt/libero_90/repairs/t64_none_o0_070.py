def program(robot):
    objects = robot.objects()
    tray = next(o for o in objects if o.category == "tray")
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    right, left = bowls[0], bowls[-1]
    stack_xy = left.pos[:2]

    robot.grasp(right)
    robot.place_on(left)
    robot.grasp(left)
    robot.place_on(tray)

    bowls = [o for o in robot.objects() if o.category == "bowl"]
    base = min(bowls, key=lambda o: math.dist(o.pos[:2], tray.pos[:2]))
    if math.dist(base.pos[:2], tray.pos[:2]) >= min(tray.size[:2]) / 2:
        return

    others = [o for o in bowls if o is not base]
    if all(math.dist(o.pos[:2], base.pos[:2]) > min(base.size[:2]) / 2
           for o in others):
        top = min(others, key=lambda o: math.dist(o.pos[:2], stack_xy))
        robot.grasp(top)
        robot.place_on(base)
