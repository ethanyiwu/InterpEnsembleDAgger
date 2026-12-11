def program(robot):
    bowls = [o for o in robot.objects() if o.category == "bowl" and "black" in o.description]
    front = max(bowls, key=lambda o: o.pos[0])
    rest = [b for b in bowls if b is not front]
    middle = max(rest, key=lambda o: o.pos[0])
    robot.grasp(front)
    robot.place_on(middle)
