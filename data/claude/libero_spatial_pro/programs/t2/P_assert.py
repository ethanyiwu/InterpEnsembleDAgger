def program(robot):
    objs = robot.objects()
    bowls = [o for o in objs if o.category == "bowl" and "black" in o.description.lower()]
    plates = [o for o in objs if o.category == "plate"]
    assert len(plates) == 1, "expected exactly one plate"
    assert len(bowls) >= 1, "expected at least one black bowl"
    plate = plates[0]

    def d_center(o):
        return math.hypot(o.pos[0], o.pos[1])

    bowls.sort(key=d_center)
    target = bowls[0]
    assert d_center(target) < 0.15, "no black bowl near the table center"
    if len(bowls) > 1:
        assert d_center(bowls[1]) - d_center(target) > 0.1, "ambiguous: multiple black bowls near center"
    assert math.hypot(target.pos[0] - plate.pos[0], target.pos[1] - plate.pos[1]) > 0.05, "bowl already on plate"

    robot.grasp(target)
    robot.place_on(plate)
