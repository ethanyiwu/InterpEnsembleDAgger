def program(robot):
    bowls = [
        o for o in robot.objects()
        if o.category == "bowl" and "black" in o.description.lower()
    ]
    points = [o.pos[:2] for o in bowls]
    (ax, ay), (bx, by) = max(
        ((a, b) for a in points for b in points),
        key=lambda pair: sum((b - a) ** 2 for a, b in zip(*pair)),
    )
    dx, dy = bx - ax, by - ay
    offset = max(abs(dx * (y - ay) - dy * (x - ax)) for x, y in points)
    if 3 * offset > dx * dx + dy * dy:
        dx, dy = 1, 0
    if (dy if abs(dy) >= abs(dx) else dx) < 0:
        dx, dy = -dx, -dy
    bowls.sort(key=lambda o: dx * o.pos[0] + dy * o.pos[1])

    cabinet = next(o for o in robot.fixtures() if o.category == "cabinet")
    robot.grasp(bowls[len(bowls) // 2])
    robot.place_on(cabinet)
