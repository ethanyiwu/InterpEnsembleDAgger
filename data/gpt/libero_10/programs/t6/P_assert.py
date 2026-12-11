def program(robot):
    objects = robot.objects()
    plates = [o for o in objects if o.category == "plate"]
    mugs = [o for o in objects if o.description.lower() == "white mug"]
    puddings = [o for o in objects if "chocolate pudding" in o.description.lower()]
    assert len(plates) == len(mugs) == len(puddings) == 1
    plate, mug, pudding = plates[0], mugs[0], puddings[0]
    assert plate is not mug and plate is not pudding and mug is not pudding

    scene = objects + robot.fixtures()
    for o in scene:
        assert len(o.pos) == len(o.size) == 3
        assert all(math.isfinite(v) for v in o.pos + o.size)
        assert all(v > 0 for v in o.size)
    assert all(mug.size[i] <= plate.size[i] for i in (0, 1))

    x = plate.pos[0]
    y = plate.pos[1] - (plate.size[1] + pudding.size[1]) / 2 - 0.03
    for o in scene:
        if o is mug or o is pudding:
            continue
        assert (
            abs(x - o.pos[0]) > (pudding.size[0] + o.size[0]) / 2 + 0.01
            or abs(y - o.pos[1]) > (pudding.size[1] + o.size[1]) / 2 + 0.01
        )

    robot.grasp(mug)
    robot.place_on(plate)
    robot.grasp(pudding)
    robot.place_at(x, y)
