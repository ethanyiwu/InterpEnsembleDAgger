def program(robot):
    objects = robot.objects()
    basket = next((obj for obj in objects if obj.category == "basket"), None)
    if basket is None:
        return

    fridge_items = (
        "milk", "cheese", "butter", "juice", "yogurt", "yoghurt", "eggs",
        "ketchup", "salad dressing", "bbq sauce", "barbecue sauce",
        "mayonnaise", "mustard", "sour cream",
    )
    for obj in objects:
        if obj is basket or not any(item in obj.description.lower() for item in fridge_items):
            continue
        for _ in range(3):
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            robot.place_on(basket)
            break
