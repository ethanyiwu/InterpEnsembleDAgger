def program(robot):
    bowls = [o for o in robot.objects() if o.category == "bowl" and "black" in o.description]
    plate = next(o for o in robot.objects() if o.category == "plate")

    # Find the two bowls farthest apart; they define the row's ends.
    a, b = max(((p, q) for i, p in enumerate(bowls) for q in bowls[i + 1:]),
               key=lambda pq: math.hypot(pq[0].pos[0] - pq[1].pos[0], pq[0].pos[1] - pq[1].pos[1]))
    ax, ay = b.pos[0] - a.pos[0], b.pos[1] - a.pos[1]

    # Project every bowl onto that axis and take the median.
    ordered = sorted(bowls, key=lambda o: (o.pos[0] - a.pos[0]) * ax + (o.pos[1] - a.pos[1]) * ay)
    target = ordered[len(ordered) // 2]

    for _ in range(3):
        try:
            robot.grasp(target)
            break
        except PrimitiveError:
            pass
    robot.place_on(plate)
