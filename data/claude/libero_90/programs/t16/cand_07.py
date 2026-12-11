def program(robot):
    bowls = [o for o in robot.objects() if o.category == "bowl" and "black" in o.description]
    front = max(bowls, key=lambda o: o.pos[0])
    middle = min(bowls, key=lambda b: sum(abs(b.pos[0] - o.pos[0]) for o in bowls))
    robot.grasp(front)
    robot.place_on(middle)
