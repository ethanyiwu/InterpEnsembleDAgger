def program(robot):
    objects = robot.objects()
    mugs = [o for o in objects
            if o.category == "mug" and o.description.strip().lower() == "yellow and white mug"]
    plates = [o for o in objects if o.category == "plate"]
    assert len(mugs) == 1
    assert len(plates) >= 2
    plates.sort(key=lambda o: o.pos[1])  # Smaller y is farther right.
    assert plates[0].pos[1] < plates[1].pos[1]
    robot.grasp(mugs[0])
    robot.place_on(plates[0])
