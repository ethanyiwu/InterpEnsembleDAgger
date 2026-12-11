def program(robot):
    objs = robot.objects()
    baskets = [o for o in objs if o.category == "basket"]
    assert len(baskets) == 1, "expected exactly one basket"
    basket = baskets[0]

    fridge_kw = ("milk", "butter", "cream cheese", "orange juice", "yogurt", "cheese", "juice")
    pantry_kw = ("soup", "tomato sauce", "can", "ketchup", "chocolate pudding", "cookies", "crackers")

    def is_fridge(o):
        d = o.description.lower()
        f = any(k in d for k in fridge_kw)
        p = any(k in d for k in pantry_kw) or o.category == "can"
        assert f != p, f"cannot classify '{o.description}' as fridge or pantry item"
        return f

    items = [o for o in objs if o is not basket]
    fridge_items = [o for o in items if is_fridge(o)]
    assert len(fridge_items) > 0, "no fridge items found"

    bx, by, _ = basket.pos
    bdx, bdy, _ = basket.size
    for o in fridge_items:
        ox, oy, _ = o.pos
        assert not (abs(ox - bx) < bdx / 2 and abs(oy - by) < bdy / 2), \
            f"'{o.description}' already appears to be in the basket"

    for o in fridge_items:
        try:
            robot.grasp(o)
        except PrimitiveError:
            robot.grasp(o)
        robot.place_on(basket)
