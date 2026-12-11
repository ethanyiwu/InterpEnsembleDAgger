def program(robot):
    import math

    objects = robot.objects()
    tray = next(obj for obj in objects if obj.category == "tray")
    bowls = sorted((obj for obj in objects if obj.category == "bowl"),
                   key=lambda obj: obj.pos[1])
    stationary = [obj.pos for obj in bowls[1:]]

    robot.grasp(bowls[0])
    robot.place_on(tray)

    bowls = [obj for obj in robot.objects() if obj.category == "bowl"]
    right = max(bowls, key=lambda obj: min(math.dist(obj.pos, pos)
                                          for pos in stationary))
    left = min((obj for obj in bowls if obj is not right),
               key=lambda obj: math.dist(obj.pos, stationary[-1]))
    robot.grasp(left)
    robot.place_on(right)
