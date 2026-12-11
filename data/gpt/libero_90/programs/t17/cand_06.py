def program(robot):
    bowls = [o for o in robot.objects()
             if o.category == "bowl" and "black" in o.description.lower()]
    front = min(bowls, key=lambda o: o.pos[0])
    back = max(bowls, key=lambda o: o.pos[0])
    middle = next(o for o in bowls if o is not front and o is not back)
    robot.grasp(middle)
    robot.place_on(back)
