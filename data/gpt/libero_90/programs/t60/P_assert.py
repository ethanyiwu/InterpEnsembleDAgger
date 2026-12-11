def program(robot):
    objects = robot.objects()
    bowls = [o for o in objects
             if o.category == "bowl" and "black" in o.description.lower().split()]
    trays = [o for o in objects if o.category == "tray"]
    assert bowls, "No black bowl found"
    assert len(trays) == 1, "Expected exactly one tray"
    bowls.sort(key=lambda o: o.pos[1], reverse=True)
    assert len(bowls) == 1 or bowls[0].pos[1] > bowls[1].pos[1], "Ambiguous left bowl"
    robot.grasp(bowls[0])
    robot.place_on(trays[0])
