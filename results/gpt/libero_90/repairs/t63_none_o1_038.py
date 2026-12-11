def program(robot):
    objects = robot.objects()
    tray = next(obj for obj in objects if obj.category == "tray")
    bowls = [obj for obj in objects if obj.category == "bowl"]
    left = max(bowls, key=lambda obj: obj.pos[1])
    right = min(bowls, key=lambda obj: obj.pos[1])
    left_xy, right_pos = tuple(left.pos[:2]), tuple(right.pos)

    def current_bowls():
        return [obj for obj in robot.objects() if obj.category == "bowl"]

    def in_tray(obj):
        return all(abs(obj.pos[i] - tray.pos[i]) <= tray.size[i] / 2
                   for i in (0, 1))

    robot.grasp(left)
    robot.place_on(right)
    right = min(current_bowls(), key=lambda obj: math.dist(obj.pos, right_pos))
    try:
        robot.grasp(right)
    except PrimitiveError:
        pass
    else:
        robot.place_on(tray)

    bowls = current_bowls()
    landed = [obj for obj in bowls if in_tray(obj)]
    if len(landed) >= 2:
        return

    if landed:
        right = landed[0]
    else:
        right = min(bowls, key=lambda obj: math.dist(obj.pos, right_pos))
        left = min((obj for obj in bowls if obj is not right),
                   key=lambda obj: math.dist(obj.pos, right.pos))
        if math.dist(left.pos[:2], right.pos[:2]) < right.size[1] / 2:
            robot.grasp(left)
            robot.place_at(*left_xy)
            right = min(current_bowls(), key=lambda obj: math.dist(obj.pos, right_pos))
        robot.grasp(right)
        robot.place_at(*tray.pos[:2])
        bowls = current_bowls()
        right = min(bowls, key=lambda obj: math.dist(obj.pos[:2], tray.pos[:2]))

    left = min((obj for obj in bowls if obj is not right),
               key=lambda obj: min(math.dist(obj.pos[:2], left_xy),
                                   math.dist(obj.pos[:2], right_pos[:2])))
    robot.grasp(left)
    robot.place_on(right)
