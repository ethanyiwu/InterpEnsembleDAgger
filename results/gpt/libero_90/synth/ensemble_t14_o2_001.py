def program(robot):
    objects = robot.objects()
    bowls = sorted(
        (o for o in objects if o.category == "bowl" and "black" in o.description.lower()),
        key=lambda o: (o.pos[0], o.pos[1]),
    )
    plate = next(o for o in objects if o.category == "plate")
    robot.grasp(bowls[len(bowls) // 2])
    robot.place_on(plate)
