def program(robot):
    bowls = [
        o for o in robot.objects()
        if o.category == "bowl" and "black" in o.description.lower()
    ]
    directions = (
        (b.pos[0] - a.pos[0], b.pos[1] - a.pos[1])
        for a in bowls for b in bowls
    )
    dx, dy = max(directions, key=lambda d: d[0] ** 2 + d[1] ** 2)
    if (dy if abs(dy) >= abs(dx) else dx) < 0:
        dx, dy = -dx, -dy
    bowls.sort(key=lambda o: dx * o.pos[0] + dy * o.pos[1])

    cabinet = next(o for o in robot.fixtures() if o.category == "cabinet")
    robot.grasp(bowls[len(bowls) // 2])
    robot.place_on(cabinet)
