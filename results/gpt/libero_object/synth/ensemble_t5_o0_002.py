def program(robot):
    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
    fridge_items = (
        "milk", "cheese", "butter", "juice", "yogurt", "yoghurt", "eggs",
        "sour cream", "pudding", "salad dressing", "bbq sauce",
        "barbecue sauce", "ketchup", "mayonnaise", "mustard",
    )
    for obj in objects:
        name = (obj.category + " " + obj.description).lower().replace("_", " ")
        if obj is basket or "peanut butter" in name or "pudding mix" in name:
            continue
        if any(item in name for item in fridge_items):
            for _ in range(3):
                try:
                    robot.grasp(obj)
                except PrimitiveError:
                    continue
                robot.place_on(basket)
                break
