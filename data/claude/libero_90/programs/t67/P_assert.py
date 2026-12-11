def program(robot):
    objs = robot.objects()

    mugs = [o for o in objs if o.category == "mug" and o.description.strip().lower() == "white mug"]
    assert len(mugs) == 1, f"expected exactly one white mug, found {len(mugs)}"
    mug = mugs[0]

    plates = [o for o in objs if o.category == "plate"]
    assert len(plates) == 2, f"expected exactly two plates, found {len(plates)}"
    plates.sort(key=lambda o: o.pos[1])
    right_plate, left_plate = plates
    assert left_plate.pos[1] - right_plate.pos[1] > 0.1, "plates are not clearly separated left/right"

    robot.grasp(mug)
    robot.place_on(left_plate)
