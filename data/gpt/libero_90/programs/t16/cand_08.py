def program(robot):
    bowls = [o for o in robot.objects()
             if o.category == "bowl" and "black" in o.description.lower()]
    front = min(bowls, key=lambda o: o.pos[0])
    back = max(bowls, key=lambda o: o.pos[0])
    midpoint = (front.pos[0] + back.pos[0]) / 2
    middle = min((o for o in bowls if o is not front),
                 key=lambda o: abs(o.pos[0] - midpoint))
    robot.grasp(front)
    robot.place_on(middle)
