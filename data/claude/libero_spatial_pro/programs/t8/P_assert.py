def program(robot):
    objs = robot.objects()
    plates = [o for o in objs if o.category == "plate"]
    assert len(plates) == 1, "expected exactly one plate"
    plate = plates[0]

    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description.lower()]
    assert len(bowls) >= 1, "expected at least one black bowl"

    def dist_xy(a, b):
        return math.hypot(a.pos[0] - b.pos[0], a.pos[1] - b.pos[1])

    bowls.sort(key=lambda b: dist_xy(b, plate))
    target = bowls[0]
    d0 = dist_xy(target, plate)

    # The chosen bowl must actually be "next to" the plate
    assert d0 < 0.2, "nearest black bowl is not next to the plate"
    # It must not already be on the plate
    assert d0 > 0.03 or target.pos[2] - plate.pos[2] < 0.02, "bowl appears to already be on the plate"
    # The choice must be unambiguous
    if len(bowls) > 1:
        d1 = dist_xy(bowls[1], plate)
        assert d1 - d0 > 0.05, "ambiguous: multiple black bowls similarly close to the plate"

    # Nothing else should already be sitting on the plate
    for o in objs:
        if o is plate or o is target:
            continue
        on_plate = (abs(o.pos[0] - plate.pos[0]) < plate.size[0] / 2
                    and abs(o.pos[1] - plate.pos[1]) < plate.size[1] / 2
                    and o.pos[2] > plate.pos[2] + 0.005)
        assert not on_plate, "plate is already occupied"

    robot.grasp(target)
    robot.place_on(plate)
