def program(robot):
    objs = robot.objects()
    plate = next(o for o in objs if o.category == "plate")
    ramekin = next(o for o in objs if o.category == "ramekin")
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description]
    lo, hi = sorted((plate.pos[0], ramekin.pos[0]))
    mid = (lo + hi) / 2
    inside = [b for b in bowls if lo <= b.pos[0] <= hi]
    target = min(inside or bowls, key=lambda b: abs(b.pos[0] - mid))
    robot.grasp(target)
    robot.place_on(plate)
