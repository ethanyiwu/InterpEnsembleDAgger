def program(robot):
    bowls = [o for o in robot.objects() if o.category == "bowl" and "black" in o.description]
    cx = sum(b.pos[0] for b in bowls) / len(bowls)
    cy = sum(b.pos[1] for b in bowls) / len(bowls)
    middle = min(bowls, key=lambda b: math.hypot(b.pos[0] - cx, b.pos[1] - cy))
    rest = [b for b in bowls if b is not middle]
    back = max(rest, key=lambda b: b.pos[0])
    robot.grasp(middle)
    robot.place_on(back)
