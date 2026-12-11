def program(robot):
    objs = robot.objects()
    plates = [o for o in objs if o.category == "plate"]
    left_plate = max(plates, key=lambda o: o.pos[1])
    right_plate = min(plates, key=lambda o: o.pos[1])

    mugs = [o for o in objs if o.category == "mug"]
    yellow_white = next(m for m in mugs if {"yellow", "white"} <= set(m.description.split()))
    plain_white = next(m for m in mugs if "white" in m.description.split()
                       and "yellow" not in m.description.split())

    for obj, target in ((plain_white, left_plate), (yellow_white, right_plate)):
        for attempt in range(3):
            try:
                robot.grasp(obj)
                break
            except PrimitiveError:
                if attempt == 2:
                    raise
        robot.place_on(target)
