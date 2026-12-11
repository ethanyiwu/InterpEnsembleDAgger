def program(robot):
    bowls = [o for o in robot.objects()
             if o.category == "bowl" and "black" in o.description.lower()]
    back = max(bowls, key=lambda o: o.pos[0])
    middle = min(bowls, key=lambda o: sum(
        abs(o.pos[0] - b.pos[0]) for b in bowls))
    robot.grasp(middle)
    robot.place_on(back)
