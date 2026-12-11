def program(robot):
    objs = robot.objects()
    plates = [o for o in objs if o.category == "plate"]
    left_plate = max(plates, key=lambda o: o.pos[1])
    right_plate = min(plates, key=lambda o: o.pos[1])

    mugs = [o for o in objs if o.category == "mug"]
    yellow_mug = next(m for m in mugs if "yellow" in m.description)
    white_mug = next(m for m in mugs if "white" in m.description and "yellow" not in m.description)

    def pick_and_place(obj, target):
        for attempt in range(3):
            try:
                robot.grasp(obj)
                break
            except PrimitiveError:
                if attempt == 2:
                    raise
        robot.place_on(target)

    pick_and_place(white_mug, left_plate)
    pick_and_place(yellow_mug, right_plate)
