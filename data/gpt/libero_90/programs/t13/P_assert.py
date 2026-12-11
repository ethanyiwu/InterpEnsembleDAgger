def program(robot):
    objects = robot.objects()
    bowls = [o for o in objects
             if o.category == "bowl" and "black" in o.description.lower().split()]
    plates = [o for o in objects if o.category == "plate"]
    assert bowls, "No black bowl found"
    assert len(plates) == 1, "Expected exactly one plate"

    front_x = min(o.pos[0] for o in bowls)
    front = [o for o in bowls if o.pos[0] == front_x]
    assert len(front) == 1, "Front black bowl is ambiguous"

    robot.grasp(front[0])
    robot.place_on(plates[0])
