def program(robot):
    bowls = [o for o in robot.objects() if o.category == "bowl" and "black" in o.description]
    middle = min(bowls, key=lambda o: math.hypot(o.pos[0], o.pos[1]))
    rest = [b for b in bowls if b is not middle]
    back = max(rest, key=lambda o: o.pos[0])
    robot.grasp(middle)
    robot.place_on(back)
