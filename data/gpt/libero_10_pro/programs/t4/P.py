def program(robot):
    objects = robot.objects()
    plates = sorted(
        (o for o in objects if o.category == "plate"),
        key=lambda o: o.pos[1],
        reverse=True,
    )
    white = next(o for o in objects if o.category == "mug" and o.description == "white mug")
    yellow_white = next(o for o in objects if o.category == "mug" and o.description == "yellow and white mug")
    robot.grasp(white)
    robot.place_on(plates[0])
    robot.grasp(yellow_white)
    robot.place_on(plates[-1])
