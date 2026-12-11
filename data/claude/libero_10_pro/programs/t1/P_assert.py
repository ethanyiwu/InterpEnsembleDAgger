def program(robot):
    objs = robot.objects()

    def find(pred):
        return [o for o in objs if pred(o)]

    creams = find(lambda o: "cream cheese" in o.description.lower() or o.category == "cream_cheese")
    butters = find(lambda o: "butter" in o.description.lower())
    baskets = find(lambda o: o.category == "basket")

    assert len(creams) == 1, f"expected exactly one cream cheese box, found {len(creams)}"
    assert len(butters) == 1, f"expected exactly one butter, found {len(butters)}"
    assert len(baskets) == 1, f"expected exactly one basket, found {len(baskets)}"
    cream, butter, basket = creams[0], butters[0], baskets[0]
    assert cream is not butter, "cream cheese box and butter resolved to the same object"
    assert basket not in (cream, butter), "basket resolved to one of the items"

    def is_in_basket(o):
        bx, by, _ = basket.pos
        sx, sy, _ = basket.size
        return abs(o.pos[0] - bx) <= sx / 2 and abs(o.pos[1] - by) <= sy / 2

    for item in (cream, butter):
        if is_in_basket(item):
            continue
        for attempt in range(3):
            try:
                robot.grasp(item)
                break
            except PrimitiveError:
                if attempt == 2:
                    raise
        robot.place_on(basket)
