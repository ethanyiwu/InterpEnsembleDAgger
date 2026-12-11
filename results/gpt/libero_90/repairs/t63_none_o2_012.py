def program(robot):
    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    right, left = bowls[0], bowls[-1]
    tray = next(o for o in objects if o.category == "tray")

    def distance2(bowl, pos):
        return sum((a - b) ** 2 for a, b in zip(bowl.pos, pos))

    if any(abs(right.pos[i] - tray.pos[i]) > tray.size[i] / 2
           for i in range(2)):
        stationary = [tuple(bowl.pos) for bowl in bowls[1:]]
        robot.grasp(right)
        robot.place_on(tray)

        bowls = [o for o in robot.objects() if o.category == "bowl"]
        left = min(bowls, key=lambda bowl: distance2(bowl, stationary[-1]))
        right = max((bowl for bowl in bowls if bowl is not left),
                    key=lambda bowl: min(distance2(bowl, pos) for pos in stationary))

    robot.grasp(left)
    robot.place_on(right)
