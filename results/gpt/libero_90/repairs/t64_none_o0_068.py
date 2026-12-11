def program(robot):
    objects = robot.objects()
    tray = next(o for o in objects if o.category == "tray")
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    left = bowls.pop()
    original_positions = [tuple(bowl.pos) for bowl in bowls]

    robot.grasp(left)
    robot.place_on(tray)

    bowls = [o for o in robot.objects() if o.category == "bowl"]
    stationary = []
    for pos in original_positions:
        i = min(range(len(bowls)), key=lambda i: math.dist(bowls[i].pos, pos))
        stationary.append(bowls.pop(i))

    robot.grasp(stationary[0])
    robot.place_on(bowls[0])
