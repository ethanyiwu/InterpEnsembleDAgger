def program(robot):
    objs = robot.objects()

    def find(pred):
        return [o for o in objs if pred(o)]

    plates = find(lambda o: o.category == "plate")
    white_mugs = find(lambda o: o.category == "mug" and "white" in o.description.lower())
    puddings = find(lambda o: "chocolate pudding" in o.description.lower())

    assert len(plates) == 1, f"expected exactly 1 plate, found {len(plates)}"
    assert len(white_mugs) == 1, f"expected exactly 1 white mug, found {len(white_mugs)}"
    assert len(puddings) == 1, f"expected exactly 1 chocolate pudding, found {len(puddings)}"

    plate, mug, pudding = plates[0], white_mugs[0], puddings[0]

    # Nothing else should already be sitting on the plate (besides the mug if it is already there).
    for o in objs:
        if o is plate or o is mug:
            continue
        on_plate = (abs(o.pos[0] - plate.pos[0]) < plate.size[0] / 2
                    and abs(o.pos[1] - plate.pos[1]) < plate.size[1] / 2
                    and o.pos[2] > plate.pos[2])
        assert not on_plate, f"{o.description} is already on the plate"

    # "Right" is -y. Target spot just to the right of the plate's edge.
    offset = plate.size[1] / 2 + max(pudding.size[0], pudding.size[1]) / 2 + 0.03
    tx, ty = plate.pos[0], plate.pos[1] - offset

    # Target spot must be clear of other objects (mug will be on the plate, pudding is being moved).
    for o in objs:
        if o is plate or o is mug or o is pudding:
            continue
        clearance = max(o.size[0], o.size[1]) / 2 + max(pudding.size[0], pudding.size[1]) / 2
        d = math.hypot(o.pos[0] - tx, o.pos[1] - ty)
        assert d > clearance, f"target spot right of plate is blocked by {o.description}"

    robot.grasp(mug)
    robot.place_on(plate)

    robot.grasp(pudding)
    robot.place_at(tx, ty)
