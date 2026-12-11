def program(robot):
    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    tray = next(o for o in objects if o.category == "tray")
    tx, ty = tray.pos[:2]
    left_pos = tuple(bowls[-1].pos)
    other_positions = [tuple(o.pos) for o in bowls[1:-1]]

    def locate_bowls():
        current = [o for o in robot.objects() if o.category == "bowl"]
        for pos in other_positions:
            i = min(range(len(current)), key=lambda i: math.dist(current[i].pos, pos))
            current.pop(i)
        return sorted(current, key=lambda o: math.dist(o.pos, left_pos))

    robot.grasp(bowls[0])
    robot.place_on(tray)
    left, right = locate_bowls()

    rx, ry = right.pos[:2]
    if abs(rx - tx) > tray.size[0] / 2 or abs(ry - ty) > tray.size[1] / 2:
        robot.grasp(right)
        robot.place_at(tx, ty)
        left, right = locate_bowls()

    robot.grasp(left)
    robot.place_on(right)
