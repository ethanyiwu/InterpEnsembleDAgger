def program(robot):
    bowls = sorted(
        (o for o in robot.objects()
         if o.category == "bowl" and "black" in o.description.lower()),
        key=lambda o: o.pos[0],
    )
    if len(bowls) < 2:
        return

    middle = bowls[min(len(bowls) // 2, len(bowls) - 2)]
    robot.grasp(bowls[-1])
    robot.place_on(middle)
