def program(robot):
    objs = robot.objects()

    def find(pred):
        return [o for o in objs if pred(o)]

    soups = find(lambda o: "alphabet soup" in o.description.lower())
    sauces = find(lambda o: "tomato sauce" in o.description.lower())
    baskets = find(lambda o: o.category == "basket")

    assert len(soups) == 1, f"expected exactly 1 alphabet soup, found {len(soups)}"
    assert len(sauces) == 1, f"expected exactly 1 tomato sauce, found {len(sauces)}"
    assert len(baskets) == 1, f"expected exactly 1 basket, found {len(baskets)}"

    soup, sauce, basket = soups[0], sauces[0], baskets[0]
    assert soup is not sauce, "alphabet soup and tomato sauce resolved to the same object"

    # Objects to move must be on the table (not already in/on the basket or stacked)
    def inside_basket(o):
        return (abs(o.pos[0] - basket.pos[0]) < basket.size[0] / 2
                and abs(o.pos[1] - basket.pos[1]) < basket.size[1] / 2)

    assert not inside_basket(soup), "alphabet soup already appears to be in the basket"
    assert not inside_basket(sauce), "tomato sauce already appears to be in the basket"

    # Target items should be small enough to fit in the basket footprint
    for o in (soup, sauce):
        assert o.size[0] < basket.size[0] and o.size[1] < basket.size[1], \
            f"{o.description} too large for basket"

    for o in (soup, sauce):
        robot.grasp(o)
        robot.place_on(basket)
