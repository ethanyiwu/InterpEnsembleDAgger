def program(robot):
    objs = robot.objects()

    # Exactly one red mug
    red_mugs = [o for o in objs if o.category == "mug" and "red" in o.description.lower().split()]
    assert len(red_mugs) == 1, f"expected exactly 1 red mug, found {len(red_mugs)}"
    mug = red_mugs[0]

    # Exactly two plates, clearly separated left/right (y axis: left is +y)
    plates = [o for o in objs if o.category == "plate"]
    assert len(plates) == 2, f"expected exactly 2 plates, found {len(plates)}"
    left_plate, right_plate = sorted(plates, key=lambda p: p.pos[1], reverse=True)
    assert left_plate.pos[1] - right_plate.pos[1] > max(left_plate.size[1], right_plate.size[1]), \
        "plates are not clearly separated left/right"
    assert abs(left_plate.pos[1] - right_plate.pos[1]) > abs(left_plate.pos[0] - right_plate.pos[0]), \
        "plates are not arranged side by side"

    # The mug must not already be on the right plate
    assert not (abs(mug.pos[0] - right_plate.pos[0]) < right_plate.size[0] / 2
                and abs(mug.pos[1] - right_plate.pos[1]) < right_plate.size[1] / 2), \
        "red mug already on the right plate"

    for attempt in range(3):
        try:
            robot.grasp(mug)
            break
        except PrimitiveError:
            if attempt == 2:
                raise
    robot.place_on(right_plate)
