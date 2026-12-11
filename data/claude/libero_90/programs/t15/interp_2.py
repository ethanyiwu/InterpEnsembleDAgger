def program(robot):
    bowls = [o for o in robot.objects() if o.category == "bowl" and "black" in o.description.lower()]
    n = len(bowls)
    mx = sum(b.pos[0] for b in bowls) / n
    my = sum(b.pos[1] for b in bowls) / n
    sxx = sum((b.pos[0] - mx) ** 2 for b in bowls)
    syy = sum((b.pos[1] - my) ** 2 for b in bowls)
    sxy = sum((b.pos[0] - mx) * (b.pos[1] - my) for b in bowls)
    theta = 0.5 * math.atan2(2 * sxy, sxx - syy)
    ux, uy = math.cos(theta), math.sin(theta)
    ordered = sorted(bowls, key=lambda b: (b.pos[0] - mx) * ux + (b.pos[1] - my) * uy)
    target = ordered[(n - 1) // 2]
    cabinet = next(f for f in robot.fixtures() if "cabinet" in f.category.lower() or "cabinet" in f.description.lower())
    robot.grasp(target)
    robot.place_on(cabinet)
