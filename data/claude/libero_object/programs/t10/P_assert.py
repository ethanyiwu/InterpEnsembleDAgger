def program(robot):
    objs = robot.objects()
    cans = [o for o in objs if o.category == "can"]
    baskets = [o for o in objs if o.category == "basket"]
    # "canned food" is treated as a mass noun: move every can into the basket
    assert len(cans) >= 1, "expected at least one can"
    assert len(baskets) == 1, "expected exactly one basket"
    basket = baskets[0]
    for c in cans:
        # the can must start on the table, not already inside the basket
        inside = (abs(c.pos[0] - basket.pos[0]) < basket.size[0] / 2 and
                  abs(c.pos[1] - basket.pos[1]) < basket.size[1] / 2)
        assert not inside, "can already in basket"
        # the can must be small enough to fit in the basket
        assert c.size[0] < basket.size[0] and c.size[1] < basket.size[1], "can too large for basket"
    for c in cans:
        robot.grasp(c)
        robot.place_on(basket)
