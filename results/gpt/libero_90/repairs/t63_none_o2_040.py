def program(robot):
    objects = robot.objects()
    bowls = sorted((obj for obj in objects if obj.category == "bowl"),
                   key=lambda obj: obj.pos[1])
    right, left = bowls[0], bowls[-1]
    tray = next(obj for obj in objects if obj.category == "tray")
    target = right

    if any(abs(right.pos[i] - tray.pos[i]) + right.size[i] / 2
           > tray.size[i] / 2 for i in (0, 1)):
        right_pos, left_pos = right.pos, left.pos
        other_positions = [obj.pos for obj in bowls[1:-1]]
        robot.grasp(right)
        robot.place_on(tray)

        remaining = [obj for obj in robot.objects() if obj.category == "bowl"]
        left = min(remaining, key=lambda obj: math.dist(obj.pos, left_pos))
        remaining.remove(left)
        for pos in other_positions:
            remaining.remove(min(remaining, key=lambda obj: math.dist(obj.pos, pos)))
        right = remaining[0]
        target = tray if right.pos == right_pos else right

    robot.grasp(left)
    robot.place_on(target)
