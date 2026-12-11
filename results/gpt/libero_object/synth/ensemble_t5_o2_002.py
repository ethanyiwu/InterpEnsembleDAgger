def program(robot):
    objects = robot.objects()
    basket = next((obj for obj in objects if obj.category == "basket"), None)
    if basket is None:
        return

    refrigerated = (
        "milk", "cheese", "butter", "juice", "yogurt", "yoghurt", "eggs",
        "ketchup", "salad dressing", "mayonnaise", "mustard", "sour cream",
    )
    for obj in objects:
        if obj is basket or not any(name in obj.description.lower() for name in refrigerated):
            continue
        for _ in range(3):
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            robot.place_on(basket)
            break
