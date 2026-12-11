def program(robot):
    objects = robot.objects()
    plates = [o for o in objects if o.category == "plate"]
    ramekins = [o for o in objects if o.category == "ramekin"]
    bowls = [o for o in objects
             if o.category == "bowl" and "black" in o.description.lower().split()]
    assert len(plates) == len(ramekins) == 1
    assert bowls
    plate, ramekin = plates[0], ramekins[0]
    a, b = plate.pos[:2], ramekin.pos[:2]
    assert a != b

    # Between means inside the circle whose diameter joins the landmarks.
    targets = [
        o for o in bowls
        if sum((o.pos[i] - a[i]) * (o.pos[i] - b[i])
               for i in range(2)) < 0
    ]
    assert len(targets) == 1, "Black bowl between landmarks is ambiguous or absent"
    robot.grasp(targets[0])
    robot.place_on(plate)
