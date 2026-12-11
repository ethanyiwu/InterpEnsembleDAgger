def program(robot):
    objects = robot.objects()
    bowls = sorted((obj for obj in objects if obj.category == "bowl"),
                   key=lambda obj: obj.pos[1])
    right, left = bowls[0], bowls[-1]
    tray = next(obj for obj in objects if obj.category == "tray")
    start = {right.pos, left.pos}
    other_positions = {obj.pos for obj in bowls[1:-1]}
    tx, ty, _ = tray.pos

    robot.grasp(right)
    robot.place_on(left)
    robot.grasp(left)
    robot.place_on(tray)

    bowls = [obj for obj in robot.objects()
             if obj.category == "bowl" and obj.pos not in other_positions]
    if len(bowls) != 2 or {obj.pos for obj in bowls} == start:
        return

    base, top = sorted(bowls, key=lambda obj:
                       (obj.pos[0] - tx) ** 2 + (obj.pos[1] - ty) ** 2)
    separation = sum((a - b) ** 2 for a, b in zip(base.pos[:2], top.pos[:2]))
    if separation > (min(base.size[:2]) / 4) ** 2:
        robot.grasp(top)
        robot.place_on(base)
