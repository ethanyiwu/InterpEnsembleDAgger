def program(robot):
    objs = robot.objects()
    baskets = [o for o in objs if o.category == "basket"]
    assert len(baskets) == 1, "expected exactly one basket"
    basket = baskets[0]

    dairy_words = ("milk", "cream cheese", "butter", "yogurt", "cheese")
    dairy = [o for o in objs if o is not basket
             and any(w in o.description.lower() for w in dairy_words)]
    assert len(dairy) > 0, "expected at least one dairy product"
    assert all(o.category != "basket" for o in dairy)

    # Each dairy item must fit inside the basket footprint
    bx, by = basket.size[0], basket.size[1]
    for o in dairy:
        assert min(o.size[0], o.size[1]) < min(bx, by), "dairy item too large for basket"

    # Place flat items first, tallest (e.g. milk carton) last
    for o in sorted(dairy, key=lambda o: o.size[2]):
        robot.grasp(o)
        robot.place_on(basket)
