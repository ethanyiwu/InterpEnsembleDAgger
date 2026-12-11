def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description.lower()]
    plate = next(o for o in objs if o.category == "plate")
    n = len(bowls)
    mx = sum(b.pos[0] for b in bowls) / n
    my = sum(b.pos[1] for b in bowls) / n
    sxx = sum((b.pos[0] - mx) ** 2 for b in bowls)
    syy = sum((b.pos[1] - my) ** 2 for b in bowls)
    sxy = sum((b.pos[0] - mx) * (b.pos[1] - my) for b in bowls)
    theta = 0.5 * math.atan2(2 * sxy, sxx - syy)
    ux, uy = math.cos(theta), math.sin(theta)
    ranked = sorted(bowls, key=lambda b: (b.pos[0] - mx) * ux + (b.pos[1] - my) * uy)
    target = ranked[(n - 1) // 2]
    robot.grasp(target)
    robot.place_on(plate)
