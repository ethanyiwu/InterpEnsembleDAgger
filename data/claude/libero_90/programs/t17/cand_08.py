def program(robot):
    bowls = [o for o in robot.objects() if o.category == "bowl" and "black" in o.description]
    back = max(bowls, key=lambda o: o.pos[0])
    front = min(bowls, key=lambda o: o.pos[0])
    others = [b for b in bowls if b is not back and b is not front]
    mid_x = (back.pos[0] + front.pos[0]) / 2
    middle = min(others, key=lambda o: abs(o.pos[0] - mid_x))
    robot.grasp(middle)
    robot.place_on(back)
