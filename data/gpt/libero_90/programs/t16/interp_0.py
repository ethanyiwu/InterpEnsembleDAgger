def program(robot):
    bowls = sorted(
        (o for o in robot.objects()
         if o.category == "bowl" and "black" in o.description.lower()),
        key=lambda o: o.pos[0]
    )
    n = len(bowls)
    median_x = (bowls[(n - 1) // 2].pos[0] + bowls[n // 2].pos[0]) / 2
    target = min(bowls[1:], key=lambda o: abs(o.pos[0] - median_x))
    robot.grasp(bowls[0])
    robot.place_on(target)
