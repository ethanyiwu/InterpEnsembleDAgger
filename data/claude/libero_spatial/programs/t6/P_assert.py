def program(robot):
    objs = robot.objects()

    def dist(a, b):
        return math.hypot(a.pos[0] - b.pos[0], a.pos[1] - b.pos[1])

    boxes = [o for o in objs if o.category == "cookie_box"]
    plates = [o for o in objs if o.category == "plate"]
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description.lower()]

    assert len(boxes) == 1, "expected exactly one cookie box"
    assert len(plates) == 1, "expected exactly one plate"
    assert len(bowls) >= 1, "expected at least one black bowl"

    box, plate = boxes[0], plates[0]
    bowls.sort(key=lambda b: dist(b, box))
    target = bowls[0]

    # The target bowl must actually be next to the cookie box
    assert dist(target, box) < 0.2, "no black bowl is next to the cookie box"
    # The choice must be unambiguous: any other black bowl must be clearly farther away
    if len(bowls) > 1:
        assert dist(bowls[1], box) > 1.5 * dist(target, box), "ambiguous: multiple black bowls near the cookie box"
    # The bowl should not already be on the plate
    assert dist(target, plate) > 0.05, "target bowl appears to already be on the plate"

    robot.grasp(target)
    robot.place_on(plate)
