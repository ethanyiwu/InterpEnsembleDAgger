def program(robot):
    objects = robot.objects()
    tray = next(obj for obj in objects if obj.category == "tray")
    bowls = sorted((obj for obj in objects if obj.category == "bowl"),
                   key=lambda bowl: bowl.pos[1])
    stationary = [bowl.pos for bowl in bowls[1:]]

    robot.grasp(bowls[0])
    robot.place_on(tray)

    bowls = [obj for obj in robot.objects() if obj.category == "bowl"]
    right = max(bowls, key=lambda bowl: min(math.dist(bowl.pos, pos)
                                           for pos in stationary))
    left = min(bowls, key=lambda bowl: math.dist(bowl.pos, stationary[-1]))
    robot.grasp(left)
    robot.place_on(right)
