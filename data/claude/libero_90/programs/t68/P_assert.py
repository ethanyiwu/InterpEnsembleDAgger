def program(robot):
    objs = robot.objects()

    mugs = [o for o in objs if o.category == "mug" and o.description == "yellow and white mug"]
    assert len(mugs) == 1, "expected exactly one yellow and white mug"
    mug = mugs[0]

    plates = [o for o in objs if o.category == "plate"]
    assert len(plates) == 2, "expected exactly two plates"

    # y is left, so the right plate has the smaller y
    plates.sort(key=lambda p: p.pos[1])
    right_plate, left_plate = plates
    assert left_plate.pos[1] - right_plate.pos[1] > 0.1, "plates not clearly separated left/right"

    robot.grasp(mug)
    robot.place_on(right_plate)
