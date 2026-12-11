def program(robot):
    import math

    objects = robot.objects()
    tray = next(o for o in objects if o.category == "tray")
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    right, left = bowls[0], bowls[-1]
    right_pos = right.pos
    robot.grasp(left)
    robot.place_on(right)

    right = min((o for o in robot.objects() if o.category == "bowl"),
                key=lambda o: math.dist(o.pos, right_pos))
    robot.grasp(right)
    robot.place_on(tray)

    remaining = [o for o in robot.objects() if o.category == "bowl"]
    for bowl in bowls[1:-1]:
        remaining.remove(min(remaining, key=lambda o: math.dist(o.pos, bowl.pos)))
    base, top = sorted(remaining, key=lambda o: math.dist(o.pos[:2], tray.pos[:2]))
    if math.dist(base.pos[:2], top.pos[:2]) > min(base.size[:2]) / 4:
        robot.grasp(top)
        robot.place_on(base)
