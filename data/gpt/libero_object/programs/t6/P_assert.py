def program(robot):
    objects = robot.objects()
    baskets = [o for o in objects if o.category == "basket"]
    assert len(baskets) == 1, "Expected exactly one basket"
    basket = baskets[0]

    breakfast = (
        "breakfast", "orange juice", "milk", "cereal", "oatmeal",
        "granola", "bread", "toast", "bagel", "croissant", "muffin",
        "egg", "eggs", "bacon", "sausage", "pancake", "pancakes",
        "waffle", "waffles", "yogurt", "yoghurt", "coffee", "tea",
        "jam", "marmalade", "butter", "maple syrup"
    )
    items = [
        o for o in objects if o.category != "basket"
        and any(" " + word + " " in
                " " + o.description.lower().replace("-", " ") + " "
                for word in breakfast)
    ]
    assert items, "No recognized breakfast items"

    for item in items:
        robot.grasp(item)
        robot.place_on(basket)
