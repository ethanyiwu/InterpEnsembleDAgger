def program(robot):
    bowls = [o for o in robot.objects() if o.category == "bowl" and "black" in o.description]
    front = max(bowls, key=lambda o: o.pos[0])
    back = min(bowls, key=lambda o: o.pos[0])
    mid_x = (front.pos[0] + back.pos[0]) / 2
    others = [b for b in bowls if b is not front and b is not back] or [back]
    middle = min(others, key=lambda o: abs(o.pos[0] - mid_x))
    robot.grasp(front)
    robot.place_on(middle)
