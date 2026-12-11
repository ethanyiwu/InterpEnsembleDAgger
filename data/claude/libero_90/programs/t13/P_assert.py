def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description.lower()]
    plates = [o for o in objs if o.category == "plate"]

    # Assumptions about the scene
    assert len(bowls) >= 2, "expected multiple black bowls"
    assert len(plates) == 1, "expected exactly one plate"

    # "front" = largest x (x is forward); require a clear winner
    bowls.sort(key=lambda o: o.pos[0], reverse=True)
    front, runner_up = bowls[0], bowls[1]
    assert front.pos[0] - runner_up.pos[0] > 0.03, "front bowl is ambiguous"

    plate = plates[0]
    # The front bowl should not already be sitting on the plate
    assert not (abs(front.pos[0] - plate.pos[0]) < plate.size[0] / 2
                and abs(front.pos[1] - plate.pos[1]) < plate.size[1] / 2
                and front.pos[2] > plate.pos[2]), "front bowl already on plate"

    robot.grasp(front)
    robot.place_on(plate)
