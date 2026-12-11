def program(robot):
    objs = robot.objects()
    baskets = [o for o in objs if o.category == "basket"]
    assert len(baskets) == 1, "expected exactly one basket"
    basket = baskets[0]

    def is_tomato(o):
        d = o.description.lower()
        return "tomato" in d or "ketchup" in d

    items = [o for o in objs if o is not basket and is_tomato(o)]
    assert len(items) >= 1, "expected at least one tomato product"
    for o in items:
        assert o.category != "basket", "tomato product should not be a basket"
        assert o.size[0] < baskets[0].size[0] + 0.05 and o.size[1] < basket.size[1] + 0.05, \
            "tomato product too large for basket"

    for o in items:
        robot.grasp(o)
        robot.place_on(basket)
