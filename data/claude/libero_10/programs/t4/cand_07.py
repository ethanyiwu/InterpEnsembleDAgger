def program(robot):
    objs = robot.objects()
    mugs = [o for o in objs if o.category == "mug"]
    plates = [o for o in objs if o.category == "plate"]
    left_plate = max(plates, key=lambda o: o.pos[1])
    right_plate = min(plates, key=lambda o: o.pos[1])

    white_mug = next(o for o in mugs if set(o.description.split()) == {"white", "mug"})
    yellow_white_mug = next(o for o in mugs if "yellow" in o.description.split() and "white" in o.description.split())

    for mug, plate in ((white_mug, left_plate), (yellow_white_mug, right_plate)):
        for attempt in range(3):
            try:
                robot.grasp(mug)
                break
            except PrimitiveError:
                if attempt == 2:
                    raise
        robot.place_on(plate)
