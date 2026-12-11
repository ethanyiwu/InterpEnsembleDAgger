def program(robot):
    bowls = [o for o in robot.objects() if o.category == "bowl" and "black" in o.description]
    front = min(bowls, key=lambda o: o.pos[0])
    rest = [b for b in bowls if b is not front]
    middle = min(rest, key=lambda o: math.hypot(o.pos[0], o.pos[1]))
    robot.grasp(front)
    robot.place_on(middle)
