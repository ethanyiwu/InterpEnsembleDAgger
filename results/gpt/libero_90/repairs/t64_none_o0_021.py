def program(robot):
    objects = robot.objects()
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    tray = next(o for o in objects if o.category == "tray")
    stationary = [tuple(bowl.pos) for bowl in bowls[:-1]]

    robot.grasp(bowls[-1])
    robot.place_on(tray)

    remaining = [o for o in robot.objects() if o.category == "bowl"]
    matched = []
    for pos in stationary:
        index = min(range(len(remaining)), key=lambda i: sum(
            (a - b) ** 2 for a, b in zip(remaining[i].pos, pos)
        ))
        matched.append(remaining.pop(index))

    right_bowl, left_bowl = matched[0], remaining[0]
    robot.grasp(right_bowl)
    robot.place_on(left_bowl)
