def program(robot):
    bowls = [o for o in robot.objects() if o.category == "bowl" and "black" in o.description]
    front = max(bowls, key=lambda o: o.pos[0])
    cx = sum(o.pos[0] for o in bowls) / len(bowls)
    cy = sum(o.pos[1] for o in bowls) / len(bowls)
    others = [o for o in bowls if o is not front]
    middle = min(others, key=lambda o: math.hypot(o.pos[0] - cx, o.pos[1] - cy))
    robot.grasp(front)
    robot.place_on(middle)
