def program(robot):
    def bowls():
        return [obj for obj in robot.objects() if obj.category == "bowl"]

    def distance_sq(obj, x, y):
        return (obj.pos[0] - x)**2 + (obj.pos[1] - y)**2

    right, left = sorted(bowls(), key=lambda obj: obj.pos[1])
    tray = next(obj for obj in robot.objects() if obj.category == "tray")
    rx, ry, _ = right.pos
    lx, ly, _ = left.pos
    tx, ty, _ = tray.pos

    robot.grasp(right)
    robot.place_on(left)

    # Stage the top bowl while transferring the base.
    robot.grasp(max(bowls(), key=lambda obj: obj.pos[2]))
    robot.place_at(rx, ry)
    robot.grasp(min(bowls(), key=lambda obj: distance_sq(obj, lx, ly)))
    robot.place_on(tray)

    left, right = sorted(bowls(), key=lambda obj: distance_sq(obj, tx, ty))
    robot.grasp(right)
    robot.place_on(left)
