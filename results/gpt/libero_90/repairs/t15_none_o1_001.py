def program(robot):
    bowls = sorted(
        (o for o in robot.objects()
         if o.category == "bowl" and "black" in o.description.lower()),
        key=lambda o: o.pos[1],
    )
    a, b = max(
        ((a, b) for i, a in enumerate(bowls) for b in bowls[i:]),
        key=lambda pair: sum((u - v) ** 2 for u, v in zip(
            pair[0].pos[:2], pair[1].pos[:2])),
    )
    dx, dy = b.pos[0] - a.pos[0], b.pos[1] - a.pos[1]
    bowls.sort(key=lambda o: o.pos[0] * dx + o.pos[1] * dy)
    cabinet = next(o for o in robot.fixtures() if o.category == "cabinet")
    robot.grasp(bowls[len(bowls) // 2])
    robot.place_on(cabinet)
