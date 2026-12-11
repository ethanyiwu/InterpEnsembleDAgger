def program(robot):
    objects = robot.objects()
    plates = [o for o in objects if o.category == "plate"]
    left = max(plates, key=lambda o: o.pos[1])
    right = min(plates, key=lambda o: o.pos[1])
    mugs = [o for o in objects if o.category == "mug"]
    yellow_white = next(o for o in mugs if "yellow" in o.description and "white" in o.description)
    white = next(o for o in mugs if "white" in o.description and "yellow" not in o.description)
    for mug, plate in ((white, left), (yellow_white, right)):
        robot.grasp(mug)
        robot.place_on(plate)
