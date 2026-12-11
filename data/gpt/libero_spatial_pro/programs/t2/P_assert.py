def program(robot):
    objects = robot.objects()
    bowls = [o for o in objects
             if o.category == "bowl" and "black" in o.description.lower()]
    plates = [o for o in objects if o.category == "plate"]
    assert bowls, "No black bowl found"
    assert len(plates) == 1, "Expected exactly one plate"

    central = [b for b in bowls if math.hypot(b.pos[0], b.pos[1]) < 0.15]
    assert len(central) == 1, "Expected one black bowl within 15 cm of table center"

    robot.grasp(central[0])
    robot.place_on(plates[0])
