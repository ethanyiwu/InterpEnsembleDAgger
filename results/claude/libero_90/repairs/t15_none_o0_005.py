def program(robot):
    bowls = [o for o in robot.objects() if o.category == "bowl" and "black" in o.description.lower()]
    if not bowls:
        bowls = [o for o in robot.objects() if o.category == "bowl"]
    if len(bowls) <= 2:
        target = bowls[0]
    else:
        xs = [b.pos[0] for b in bowls]
        ys = [b.pos[1] for b in bowls]
        axis = 0 if (max(xs) - min(xs)) >= (max(ys) - min(ys)) else 1
        ordered = sorted(bowls, key=lambda b: b.pos[axis])
        a, m, c = ordered[0].pos, ordered[len(ordered) // 2].pos, ordered[-1].pos
        dx, dy = c[0] - a[0], c[1] - a[1]
        length = math.hypot(dx, dy) or 1e-9
        off_line = abs(dx * (m[1] - a[1]) - dy * (m[0] - a[0])) / length
        if off_line < 0.05:
            target = ordered[len(ordered) // 2]
        else:
            target = min(bowls, key=lambda b: math.hypot(b.pos[0], b.pos[1]))
    cabinet = next(f for f in robot.fixtures() if "cabinet" in (f.category + f.description).lower())
    robot.grasp(target)
    robot.place_on(cabinet)
