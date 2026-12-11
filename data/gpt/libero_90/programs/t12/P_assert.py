def program(robot):
    objects = robot.objects()
    bowls = [o for o in objects
             if o.category == "bowl" and "black" in o.description.lower().split()]
    plates = [o for o in objects if o.category == "plate"]
    assert bowls, "No black bowl found"
    assert len(plates) == 1, "Expected exactly one plate"
    back_x = max(o.pos[0] for o in bowls)
    back = [o for o in bowls if abs(o.pos[0] - back_x) < 1e-6]
    assert len(back) == 1, "Backmost black bowl is ambiguous"
    robot.grasp(back[0])
    robot.place_on(plates[0])
