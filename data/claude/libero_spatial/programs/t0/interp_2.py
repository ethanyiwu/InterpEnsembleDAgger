def program(robot):
    objs = robot.objects()
    plate = next(o for o in objs if o.category == "plate")
    ramekin = next(o for o in objs if o.category == "ramekin")
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description]
    lo, hi = sorted((plate.pos[1], ramekin.pos[1]))
    mid = (lo + hi) / 2
    between = [b for b in bowls if lo <= b.pos[1] <= hi] or bowls
    bowl = min(between, key=lambda b: abs(b.pos[1] - mid))
    robot.grasp(bowl)
    robot.place_on(plate)
