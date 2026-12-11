def program(robot):
    bowls = [o for o in robot.objects() if o.category == "bowl" and "black" in o.description]
    back = max(bowls, key=lambda o: o.pos[0])
    front = min(bowls, key=lambda o: o.pos[0])
    mean_x = sum(o.pos[0] for o in bowls) / len(bowls)
    rest = [o for o in bowls if o is not back and o is not front] or bowls
    middle = min(rest, key=lambda o: abs(o.pos[0] - mean_x))
    robot.grasp(middle)
    robot.place_on(back)
