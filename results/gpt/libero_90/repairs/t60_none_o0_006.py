def program(robot):
    objects = robot.objects()
    bowl = max(
        (o for o in objects if o.category == "bowl" and "black" in o.description.lower()),
        key=lambda o: (o.pos[1], -o.pos[0]),
    )
    tray = next(o for o in objects if o.category == "tray")
    robot.grasp(bowl)
    robot.place_at(tray.pos[0], tray.pos[1])
