def program(robot):
    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    right, left = bowls[0], bowls[-1]
    tray = next(o for o in objects if o.category == "tray")
    right_x, right_y, _ = right.pos
    left_pos = tuple(left.pos)

    robot.grasp(right)
    robot.place_on(left)

    bowls = [o for o in robot.objects() if o.category == "bowl"]
    base = min(bowls, key=lambda o: sum((a - b)**2 for a, b in zip(o.pos, left_pos)))
    try:
        robot.grasp(base)
    except PrimitiveError:
        top = next(o for o in bowls if o is not base)
        robot.grasp(top)
        robot.place_at(right_x, right_y)
        robot.grasp(base)
    robot.place_on(tray)

    tx, ty, _ = tray.pos
    bowls = sorted((o for o in robot.objects() if o.category == "bowl"),
                   key=lambda o: (o.pos[0] - tx)**2 + (o.pos[1] - ty)**2)
    base, top = bowls[:2]
    bx, by, _ = base.pos
    if (abs(bx - tx) < tray.size[0] / 2
            and abs(by - ty) < tray.size[1] / 2
            and (top.pos[0] - bx)**2 + (top.pos[1] - by)**2 > (base.size[1] / 2)**2):
        robot.grasp(top)
        robot.place_on(base)
