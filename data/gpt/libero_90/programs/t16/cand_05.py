def program(robot):
    bowls = [o for o in robot.objects()
             if o.category == "bowl" and "black" in o.description.lower()]
    front = min(bowls, key=lambda o: o.pos[0])
    middle = min(bowls, key=lambda o: sum(
        abs(o.pos[0] - b.pos[0]) for b in bowls))
    robot.grasp(front)
    robot.place_on(middle)
