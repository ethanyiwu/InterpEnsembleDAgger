def program(robot):
    objects = robot.objects()
    mugs = [o for o in objects if o.category == "mug"]
    mug = next(o for o in mugs if "red" in o.description.lower())
    plates = sorted(
        (o for o in objects if o.category == "plate"),
        key=lambda o: o.pos[1]
    )
    robot.grasp(mug)
    robot.place_on(plates[-1])
