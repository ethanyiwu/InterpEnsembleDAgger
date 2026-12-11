def program(robot):
    objects = robot.objects()
    cans = [obj for obj in objects if obj.category == "can"]
    baskets = [obj for obj in objects if obj.category == "basket"]
    assert cans, "Expected at least one canned food item"
    assert len(baskets) == 1, "Expected exactly one basket"
    for can in cans:
        robot.grasp(can)
        robot.place_on(baskets[0])
