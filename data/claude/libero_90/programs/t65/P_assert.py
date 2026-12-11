def program(robot):
    objs = robot.objects()
    red_mugs = [o for o in objs if o.category == "mug" and "red" in o.description.lower()]
    plates = [o for o in objs if o.category == "plate"]
    assert len(red_mugs) == 1, "expected exactly one red mug"
    assert len(plates) == 2, "expected exactly two plates"
    left, right = sorted(plates, key=lambda p: p.pos[1], reverse=True)
    assert left.pos[1] - right.pos[1] > 0.1, "plates not clearly separated left/right"
    robot.grasp(red_mugs[0])
    robot.place_on(left)
