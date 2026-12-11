def program(robot):
    bowls = sorted(
        (o for o in robot.objects()
         if o.category == "bowl" and "black" in o.description.lower()),
        key=lambda o: o.pos[1],
    )
    a, b = max(
        ((a, b) for i, a in enumerate(bowls) for b in bowls[i:]),
        key=lambda p: (p[1].pos[0] - p[0].pos[0]) ** 2
                    + (p[1].pos[1] - p[0].pos[1]) ** 2,
    )
    x, y, _ = a.pos
    dx, dy = b.pos[0] - x, b.pos[1] - y
    if all(abs(dx * (o.pos[1] - y) - dy * (o.pos[0] - x))
           <= 0.25 * (dx * dx + dy * dy) for o in bowls):
        bowls.sort(key=lambda o: dx * o.pos[0] + dy * o.pos[1])
    else:
        bowls.sort(key=lambda o: o.pos[0])

    cabinet = next(o for o in robot.fixtures() if o.category == "cabinet")
    robot.grasp(bowls[len(bowls) // 2])
    robot.place_on(cabinet)
