def program(robot):
    objects = robot.objects()
    mugs = [o for o in objects if o.category == "mug"]
    yellow = next(o for o in mugs if "yellow" in o.description.lower())
    white = next(o for o in mugs if o is not yellow and "white" in o.description.lower())
    plate = min((o for o in objects if o.category == "plate"),
                key=lambda o: o.pos[1])
    for mug in (yellow, white):
        robot.grasp(mug)
        robot.place_on(plate)
