def program(robot):
    objects = robot.objects()
    bowls = [o for o in objects if o.category == "bowl"]
    left = max(bowls, key=lambda o: o.pos[1])
    right = min(bowls, key=lambda o: o.pos[1])
    tray = next(o for o in objects if o.category == "tray")
    left_pos = left.pos

    robot.grasp(right)
    robot.place_on(tray)

    def distance_xy(obj, pos):
        return (obj.pos[0] - pos[0]) ** 2 + (obj.pos[1] - pos[1]) ** 2

    bowls = [o for o in robot.objects() if o.category == "bowl"]
    left = min(bowls, key=lambda o: distance_xy(o, left_pos))
    right = min((o for o in bowls if o is not left),
                key=lambda o: distance_xy(o, tray.pos))

    robot.grasp(left)
    robot.place_on(right)
