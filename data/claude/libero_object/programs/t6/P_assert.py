def program(robot):
    objs = robot.objects()

    BREAKFAST = ("orange juice", "milk", "butter", "cream cheese", "cereal", "yogurt", "bread", "coffee")
    NON_BREAKFAST = ("bbq sauce", "alphabet soup", "salad dressing", "chocolate pudding", "ketchup", "tomato sauce")

    def is_breakfast(o):
        return any(k in o.description for k in BREAKFAST)

    def is_non_breakfast(o):
        return any(k in o.description for k in NON_BREAKFAST)

    baskets = [o for o in objs if o.category == "basket"]
    assert len(baskets) == 1, "expected exactly one basket"
    basket = baskets[0]

    others = [o for o in objs if o is not basket]
    for o in others:
        # every object must be unambiguously classified
        assert is_breakfast(o) != is_non_breakfast(o), f"cannot classify '{o.description}'"

    items = [o for o in others if is_breakfast(o)]
    assert len(items) >= 1, "no breakfast items found"

    for o in items:
        # item must be on the table, not already in the basket
        bx, by, _ = basket.pos
        hx, hy = basket.size[0] / 2, basket.size[1] / 2
        assert not (abs(o.pos[0] - bx) < hx and abs(o.pos[1] - by) < hy), f"'{o.description}' already in basket"
        # item must fit into the basket opening
        assert max(o.size[0], o.size[1]) < min(basket.size[0], basket.size[1]), f"'{o.description}' too large for basket"

    for o in items:
        robot.grasp(o)
        robot.place_on(basket)
