def program(robot):
    objects = robot.objects()
    plates = [o for o in objects if o.category == "plate"]
    mugs = [o for o in objects if o.category == "mug"]
    white = min(
        (o for o in mugs if "white" in o.description.lower()),
        key=lambda o: len(o.description),
    )
    bicolored = next(
        o for o in mugs
        if "yellow" in o.description.lower() and "white" in o.description.lower()
    )
    robot.grasp(white)
    robot.place_on(max(plates, key=lambda o: o.pos[1]))
    robot.grasp(bicolored)
    robot.place_on(min(plates, key=lambda o: o.pos[1]))
