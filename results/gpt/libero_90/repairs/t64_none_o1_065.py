def program(robot):
    import math

    objects = robot.objects()
    bowls = sorted((obj for obj in objects if obj.category == "bowl"),
                   key=lambda obj: obj.pos[1])
    left = bowls[-1]
    tray = next(obj for obj in objects if obj.category == "tray")
    stationary_positions = [bowl.pos for bowl in bowls[:-1]]

    robot.grasp(left)
    robot.place_on(tray)

    candidates = [obj for obj in robot.objects() if obj.category == "bowl"]
    stationary_bowls = []
    for pos in stationary_positions:
        index = min(range(len(candidates)),
                    key=lambda i: math.dist(candidates[i].pos, pos))
        stationary_bowls.append(candidates.pop(index))

    right, left_on_tray = stationary_bowls[0], candidates[0]
    robot.grasp(right)
    robot.place_on(left_on_tray)
