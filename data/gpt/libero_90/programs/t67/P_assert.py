def program(robot):
    objects = robot.objects()
    mugs = [o for o in objects
            if o.category == "mug" and o.description.strip().lower() == "white mug"]
    plates = [o for o in objects if o.category == "plate"]
    assert len(mugs) == 1, "Expected exactly one white mug"
    assert len(plates) >= 2, "Expected multiple plates"
    left = max(plates, key=lambda o: o.pos[1])
    assert all(left.pos[1] > p.pos[1] for p in plates if p is not left), \
        "Left plate is ambiguous"
    robot.grasp(mugs[0])
    robot.place_on(left)
