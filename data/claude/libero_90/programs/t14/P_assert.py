def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description.lower()]
    plates = [o for o in objs if o.category == "plate"]

    # Exactly three black bowls and one plate
    assert len(bowls) == 3, f"expected 3 black bowls, found {len(bowls)}"
    assert len(plates) == 1, f"expected 1 plate, found {len(plates)}"
    plate = plates[0]

    # Bowls are arranged in a row along y (left-right from the robot's view);
    # "middle" is the one between the other two along y, with clear separation
    bowls.sort(key=lambda o: o.pos[1])
    gap1 = bowls[1].pos[1] - bowls[0].pos[1]
    gap2 = bowls[2].pos[1] - bowls[1].pos[1]
    assert gap1 > 0.05 and gap2 > 0.05, "bowls not clearly separated left-to-right; 'middle' is ambiguous"
    # The row should be laid out mainly along y, not x
    y_span = bowls[2].pos[1] - bowls[0].pos[1]
    x_span = max(b.pos[0] for b in bowls) - min(b.pos[0] for b in bowls)
    assert y_span > 0.1, "bowls do not form a left-to-right row"
    middle = bowls[1]

    # Middle bowl is not already on the plate
    d = math.hypot(middle.pos[0] - plate.pos[0], middle.pos[1] - plate.pos[1])
    assert not (d < 0.03 and middle.pos[2] > plate.pos[2]), "middle bowl already on plate"

    robot.grasp(middle)
    robot.place_on(plate)
