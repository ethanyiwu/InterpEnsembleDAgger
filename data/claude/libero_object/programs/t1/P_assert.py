def program(robot):
    objs = robot.objects()
    baskets = [o for o in objs if o.category == "basket"]
    assert len(baskets) == 1, "expected exactly one basket"
    basket = baskets[0]

    def is_sauce(o):
        d = o.description.lower()
        return "sauce" in d or "ketchup" in d

    sauces = [o for o in objs if is_sauce(o)]
    assert len(sauces) >= 1, "expected at least one sauce"
    assert all(o.category != "basket" for o in sauces), "a sauce cannot be the basket"

    for s in sauces:
        robot.grasp(s)
        robot.place_on(basket)
