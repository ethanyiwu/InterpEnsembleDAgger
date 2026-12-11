def program(robot):
    import math

    objects = robot.objects()
    tray = next(o for o in objects if o.category == "tray")
    bowls = sorted((o for o in objects if o.category == "bowl"),
                   key=lambda o: o.pos[1])
    left_pos = bowls[-1].pos
    other_positions = [b.pos for b in bowls[1:-1]]

    robot.grasp(bowls[0])
    robot.place_on(tray)

    remaining = [o for o in robot.objects() if o.category == "bowl"]
    left = min(remaining, key=lambda o: math.dist(o.pos, left_pos))
    remaining.remove(left)
    for pos in other_positions:
        remaining.remove(min(remaining, key=lambda o: math.dist(o.pos, pos)))
    right, = remaining

    robot.grasp(left)
    robot.place_on(right)
