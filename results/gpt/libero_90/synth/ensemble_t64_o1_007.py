def program(robot):
    def bowls():
        return [obj for obj in robot.objects() if obj.category == "bowl"]

    def distance_squared(obj, xy):
        return (obj.pos[0] - xy[0]) ** 2 + (obj.pos[1] - xy[1]) ** 2

    right, left = sorted(bowls(), key=lambda obj: (obj.pos[1], obj.pos[0]))
    tray = next(obj for obj in robot.objects() if obj.category == "tray")
    right_xy, left_xy = right.pos[:2], left.pos[:2]

    robot.grasp(right)
    robot.place_on(left)

    robot.grasp(max(bowls(), key=lambda obj: obj.pos[2]))
    robot.place_at(*right_xy)
    robot.grasp(min(bowls(), key=lambda obj: distance_squared(obj, left_xy)))
    robot.place_on(tray)

    right, left = sorted(bowls(), key=lambda obj: distance_squared(obj, right_xy))
    robot.grasp(right)
    robot.place_on(left)
