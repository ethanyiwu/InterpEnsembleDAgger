def program(robot):
    base = (-0.66, 0.0)
    bowls = [o for o in robot.objects() if o.category == "bowl" and "black" in o.description]
    src = min(bowls, key=lambda o: math.hypot(o.pos[0] - base[0], o.pos[1] - base[1]))
    med_x = sorted(o.pos[0] for o in bowls)[len(bowls) // 2]
    rest = [o for o in bowls if o is not src]
    dst = min(rest, key=lambda o: abs(o.pos[0] - med_x))
    robot.grasp(src)
    robot.place_on(dst)
