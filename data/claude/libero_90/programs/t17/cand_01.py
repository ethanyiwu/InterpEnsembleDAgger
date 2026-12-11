def program(robot):
    bowls = [o for o in robot.objects() if o.category == "bowl" and "black" in o.description]
    # find the two bowls farthest apart; they define the line the bowls lie along
    best = None
    for i in range(len(bowls)):
        for j in range(i + 1, len(bowls)):
            a, b = bowls[i].pos, bowls[j].pos
            d = math.hypot(a[0] - b[0], a[1] - b[1])
            if best is None or d > best[0]:
                best = (d, bowls[i], bowls[j])
    _, e1, e2 = best
    # back = endpoint farther from the robot (larger x)
    back = e1 if e1.pos[0] > e2.pos[0] else e2
    front = e2 if back is e1 else e1
    ux, uy = back.pos[0] - front.pos[0], back.pos[1] - front.pos[1]
    proj = lambda o: (o.pos[0] - front.pos[0]) * ux + (o.pos[1] - front.pos[1]) * uy
    ordered = sorted(bowls, key=proj)
    middle = ordered[len(ordered) // 2]
    robot.grasp(middle)
    robot.place_on(back)
