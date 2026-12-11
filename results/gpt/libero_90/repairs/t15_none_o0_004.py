def program(robot):
    bowls = [
        o for o in robot.objects()
        if o.category == "bowl" and "black" in o.description.lower()
    ]
    points = [o.pos[:2] for o in bowls]
    (ax, ay), (bx, by) = max(
        ((a, b) for a in points for b in points),
        key=lambda p: (p[1][0] - p[0][0]) ** 2 + (p[1][1] - p[0][1]) ** 2,
    )
    dx, dy = bx - ax, by - ay
    if max(abs(dx * (y - ay) - dy * (x - ax)) for x, y in points) > (
        dx * dx + dy * dy
    ) / 2:
        xs, ys = zip(*points)
        dx, dy = (1, 0) if max(xs) - min(xs) >= max(ys) - min(ys) else (0, 1)
    if (dy if abs(dy) >= abs(dx) else dx) < 0:
        dx, dy = -dx, -dy
    bowls.sort(key=lambda o: dx * o.pos[0] + dy * o.pos[1])

    cabinet = next(o for o in robot.fixtures() if o.category == "cabinet")
    robot.grasp(bowls[len(bowls) // 2])
    robot.place_on(cabinet)
