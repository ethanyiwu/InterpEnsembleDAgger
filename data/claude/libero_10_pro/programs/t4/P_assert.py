def program(robot):
    objs = robot.objects()
    plates = [o for o in objs if o.category == "plate"]
    white = [o for o in objs if o.category == "mug" and o.description == "white mug"]
    yw = [o for o in objs if o.category == "mug" and o.description == "yellow and white mug"]
    assert len(plates) == 2, "expected exactly two plates"
    assert len(white) == 1, "expected exactly one white mug"
    assert len(yw) == 1, "expected exactly one yellow and white mug"
    left, right = sorted(plates, key=lambda p: p.pos[1], reverse=True)
    assert left.pos[1] - right.pos[1] > 0.1, "plates not clearly left/right of each other"
    assert abs(left.pos[1] - right.pos[1]) > abs(left.pos[0] - right.pos[0]), "plates not arranged left/right"

    robot.grasp(white[0])
    robot.place_on(left)
    robot.grasp(yw[0])
    robot.place_on(right)
