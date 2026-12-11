def program(robot):
    objs = robot.objects()
    plates = [o for o in objs if o.category == "plate"]
    left_plate = max(plates, key=lambda o: o.pos[1])
    right_plate = min(plates, key=lambda o: o.pos[1])

    mugs = [o for o in objs if o.category == "mug"]
    yellow_white = next(m for m in mugs if "yellow" in m.description and "white" in m.description)
    white = next(m for m in mugs if "white" in m.description and m is not yellow_white
                 and len(m.description.split()) == 2)

    def move(obj, target):
        for attempt in range(3):
            try:
                robot.grasp(obj)
                break
            except PrimitiveError:
                if attempt == 2:
                    raise
        robot.place_on(target)

    move(white, left_plate)
    move(yellow_white, right_plate)
