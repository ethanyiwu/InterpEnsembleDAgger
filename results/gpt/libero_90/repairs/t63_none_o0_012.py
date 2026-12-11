def program(robot):
    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    right, left = bowls[0], bowls[-1]
    tray = next(o for o in objects if o.category == "tray")
    lx, ly = left.pos[:2]
    tx, ty = tray.pos[:2]

    def locate_bowls():
        bowls = [o for o in robot.objects() if o.category == "bowl"]
        left = min(bowls, key=lambda o: (o.pos[0] - lx)**2 + (o.pos[1] - ly)**2)
        right = min((o for o in bowls if o is not left),
                    key=lambda o: (o.pos[0] - tx)**2 + (o.pos[1] - ty)**2)
        return left, right

    robot.grasp(right)
    robot.place_on(tray)
    left, right = locate_bowls()

    rx, ry = right.pos[:2]
    if abs(rx - tx) > tray.size[0] / 2 or abs(ry - ty) > tray.size[1] / 2:
        robot.grasp(right)
        robot.place_at(tx, ty)
        left, right = locate_bowls()

    robot.grasp(left)
    robot.place_on(right)
