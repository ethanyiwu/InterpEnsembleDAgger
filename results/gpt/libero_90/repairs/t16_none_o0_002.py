def program(robot):
    bowls = [o for o in robot.objects()
             if o.category == "bowl" and "black" in o.description.lower()]
    front = max(bowls, key=lambda o: o.pos[0])
    middle = min((o for o in bowls if o is not front),
                 key=lambda o: o.pos[0] ** 2 + o.pos[1] ** 2)
    robot.grasp(front)
    robot.place_on(middle)
