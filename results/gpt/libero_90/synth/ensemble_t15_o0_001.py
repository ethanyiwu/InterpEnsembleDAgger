def program(robot):
    bowls = sorted(
        (o for o in robot.objects()
         if o.category == "bowl" and "black" in o.description.lower()),
        key=lambda o: (o.pos[0], o.pos[1], o.pos[2]),
    )
    cabinet = next(o for o in robot.fixtures() if o.category == "cabinet")
    robot.grasp(bowls[len(bowls) // 2])
    robot.place_on(cabinet)
