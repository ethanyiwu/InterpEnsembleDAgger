def program(robot):
    objs = robot.objects()

    def d(a, b):
        return math.hypot(a.pos[0] - b.pos[0], a.pos[1] - b.pos[1])

    ramekins = [o for o in objs if o.category == "ramekin"]
    plates = [o for o in objs if o.category == "plate"]
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description.lower()]

    assert len(ramekins) == 1, "expected exactly one ramekin"
    assert len(plates) == 1, "expected exactly one plate"
    assert len(bowls) >= 1, "expected at least one black bowl"
    ramekin, plate = ramekins[0], plates[0]

    bowls.sort(key=lambda b: d(b, ramekin))
    target = bowls[0]
    # target must actually be "next to" the ramekin
    assert d(target, ramekin) < 0.2, "no black bowl is next to the ramekin"
    # choice must be unambiguous
    if len(bowls) > 1:
        assert d(bowls[1], ramekin) - d(target, ramekin) > 0.1, "ambiguous: multiple black bowls near the ramekin"
    # target bowl must not already be on the plate, and nothing should be stacked on it
    assert d(target, plate) > 0.05, "target bowl already appears to be on the plate"
    for o in objs:
        if o is not target:
            assert not (d(o, target) < 0.03 and o.pos[2] > target.pos[2]), "something is stacked on the target bowl"

    robot.grasp(target)
    robot.place_on(plate)
