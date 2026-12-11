def program(robot):
    objects = robot.objects()
    mugs = [o for o in objects
            if o.category == "mug" and o.description.strip().lower() == "red mug"]
    plates = sorted(
        [o for o in objects if o.category == "plate"],
        key=lambda o: o.pos[1]
    )
    assert len(mugs) == 1, "Expected exactly one red mug"
    assert len(plates) == 2, "Expected exactly two plates"
    assert plates[1].pos[1] > plates[0].pos[1], "Left plate is ambiguous"
    robot.grasp(mugs[0])
    robot.place_on(plates[1])
