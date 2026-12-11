def program(robot):
    objects = robot.objects()
    bowls = sorted((obj for obj in objects if obj.category == "bowl"),
                   key=lambda obj: (obj.pos[1], obj.pos[0]))
    right, left = bowls[0], bowls[-1]
    tray = next(obj for obj in objects if obj.category == "tray")
    left_pos = left.pos

    robot.grasp(right)
    robot.place_on(tray)

    bowls = [obj for obj in robot.objects() if obj.category == "bowl"]

    def distance_squared(obj, pos):
        return (obj.pos[0] - pos[0]) ** 2 + (obj.pos[1] - pos[1]) ** 2

    left = min(bowls, key=lambda obj: distance_squared(obj, left_pos))
    right = min((obj for obj in bowls if obj is not left),
                key=lambda obj: distance_squared(obj, tray.pos))
    robot.grasp(left)
    robot.place_on(right)
