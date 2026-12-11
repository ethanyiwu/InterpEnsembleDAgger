def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    fridge_items = (
        "milk", "cheese", "butter", "juice", "yogurt", "yoghurt", "eggs",
        "salad dressing", "ketchup", "bbq sauce", "barbecue sauce",
    )
    for obj in objects:
        name = (obj.category + " " + obj.description).lower().replace("_", " ")
        if obj is basket or not any(item in name for item in fridge_items):
            continue
        for _ in range(3):
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            robot.place_on(basket)
            break
