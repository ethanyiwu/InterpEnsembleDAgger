def program(robot):
    objects = robot.objects()
    mugs = [o for o in objects
            if o.category == "mug" and "red" in o.description.lower().split()]
    plates = [o for o in objects if o.category == "plate"]
    assert len(mugs) == 1, "Expected exactly one red mug"
    assert len(plates) == 2, "Expected exactly two plates"
    a, b = plates
    assert a.pos[1] != b.pos[1], "Plates must have distinct left/right positions"
    right_plate = a if a.pos[1] < b.pos[1] else b
    robot.grasp(mugs[0])
    robot.place_on(right_plate)
