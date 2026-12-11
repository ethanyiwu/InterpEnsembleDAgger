def program(robot):
    bowls = [o for o in robot.objects() if o.category == "bowl" and "black" in o.description]
    back = max(bowls, key=lambda o: o.pos[0])
    front = min(bowls, key=lambda o: o.pos[0])
    middle = next(o for o in bowls if o is not back and o is not front)
    robot.grasp(middle)
    robot.place_on(back)
