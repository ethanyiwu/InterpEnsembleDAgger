def program(robot):
    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    right, left = bowls[0], bowls[-1]
    tray = next(o for o in objects if o.category == "tray")
    right_start = tuple(right.pos)

    robot.grasp(right)
    robot.place_on(left)

    bowls = [o for o in robot.objects() if o.category == "bowl"]
    base = min(bowls, key=lambda o: math.dist(o.pos, left.pos))
    top = min((o for o in bowls if o is not base),
              key=lambda o: math.dist(o.pos, base.pos))
    top_pos = tuple(top.pos)
    try:
        robot.grasp(base)
    except PrimitiveError:
        robot.grasp(top)
        robot.place_at(*right_start[:2])
        top_pos = right_start
        robot.grasp(base)
    robot.place_on(tray)

    bowls = [o for o in robot.objects() if o.category == "bowl"]
    in_tray = [o for o in bowls if all(
        abs(o.pos[i] - tray.pos[i]) <= tray.size[i] / 2 for i in (0, 1))]
    base = min(in_tray, key=lambda o: o.pos[2])
    if not any(o.pos[2] > base.pos[2] and
               math.dist(o.pos[:2], base.pos[:2]) < min(base.size[:2]) / 4
               for o in in_tray):
        top = min((o for o in bowls if o is not base),
                  key=lambda o: math.dist(o.pos, top_pos))
        robot.grasp(top)
        robot.place_on(base)
