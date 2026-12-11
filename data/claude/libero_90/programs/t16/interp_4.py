def program(robot):
    bowls = [o for o in robot.objects() if o.category == "bowl" and "black" in o.description]
    front = min(bowls, key=lambda o: o.pos[0])
    ys = sorted(o.pos[1] for o in bowls)
    n = len(ys)
    med_y = ys[n // 2] if n % 2 else (ys[n // 2 - 1] + ys[n // 2]) / 2
    rest = [o for o in bowls if o is not front]
    middle = min(rest, key=lambda o: abs(o.pos[1] - med_y))
    robot.grasp(front)
    robot.place_on(middle)
