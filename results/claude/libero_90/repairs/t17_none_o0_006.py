def program(robot):
    bowls = [o for o in robot.objects() if o.category == "bowl" and "black" in o.description]
    xs = [o.pos[0] for o in bowls]
    axis = 0 if max(xs) - min(xs) > 0.05 else 1
    ordered = sorted(bowls, key=lambda o: o.pos[axis])
    back = ordered[0]
    middle = ordered[len(ordered) // 2] if len(ordered) >= 3 else ordered[1]
    robot.grasp(middle)
    robot.place_on(back)
