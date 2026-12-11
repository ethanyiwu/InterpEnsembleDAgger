def program(robot):
    bowls = sorted(
        (o for o in robot.objects()
         if o.category == "bowl" and "black" in o.description.lower()),
        key=lambda o: o.pos[0],
    )
    robot.grasp(bowls[-1])
    robot.place_on(bowls[len(bowls) // 2])
