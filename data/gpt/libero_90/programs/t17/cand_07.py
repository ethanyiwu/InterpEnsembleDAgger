def program(robot):
    bowls = [o for o in robot.objects()
             if o.category == "bowl" and "black" in o.description.lower()]
    back = max(bowls, key=lambda o: o.pos[0])
    middle = min(bowls, key=lambda o: abs(
        sum(b.pos[0] < o.pos[0] for b in bowls) - len(bowls) // 2))
    robot.grasp(middle)
    robot.place_on(back)
