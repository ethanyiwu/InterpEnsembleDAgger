def program(robot):
    objs = robot.objects()

    def find_one(pred, label):
        matches = [o for o in objs if pred(o)]
        assert len(matches) == 1, f"expected exactly one {label}, found {len(matches)}"
        return matches[0]

    basket = find_one(lambda o: o.category == "basket", "basket")
    soup = find_one(lambda o: "alphabet soup" in o.description.lower(), "alphabet soup")
    cheese = find_one(lambda o: "cream cheese" in o.description.lower(), "cream cheese box")

    assert soup is not basket and cheese is not basket and soup is not cheese

    for item in (soup, cheese):
        robot.grasp(item)
        robot.place_on(basket)
