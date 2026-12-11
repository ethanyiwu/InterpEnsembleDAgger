def program(robot):
    objects = robot.objects()
    bowls = [o for o in objects
             if o.category == "bowl" and "black" in o.description.lower().split()]
    plates = [o for o in objects if o.category == "plate"]
    assert len(bowls) == 3, "Expected three black bowls"
    assert len(plates) == 1, "Expected one plate"

    # Interpret middle as the middle bowl along the left-right (y) axis.
    bowls.sort(key=lambda o: o.pos[1])
    assert bowls[0].pos[1] + 0.001 < bowls[1].pos[1]
    assert bowls[1].pos[1] + 0.001 < bowls[2].pos[1]

    robot.grasp(bowls[1])
    robot.place_on(plates[0])
