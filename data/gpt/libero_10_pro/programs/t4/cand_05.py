def program(robot):
    objects = robot.objects()
    plates = [o for o in objects if o.category == "plate"]
    left = max(plates, key=lambda o: o.pos[1])
    right = min(plates, key=lambda o: o.pos[1])
    mugs = [o for o in objects if o.category == "mug"]
    white = next(o for o in mugs if "white" in o.description.lower() and "yellow" not in o.description.lower())
    yellow_white = next(o for o in mugs if all(c in o.description.lower() for c in ("yellow", "white")))
    for mug, plate in ((white, left), (yellow_white, right)):
        robot.grasp(mug)
        robot.place_on(plate)
