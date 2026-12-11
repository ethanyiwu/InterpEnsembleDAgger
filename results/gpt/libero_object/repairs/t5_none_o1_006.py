def program(robot):
    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
    fridge_items = (
        "milk", "cheese", "butter", "juice", "yogurt", "yoghurt", "eggs",
        "salad dressing", "ketchup", "bbq sauce", "barbecue sauce",
        "barbeque sauce",
    )
    for obj in objects:
        name = (obj.category + " " + obj.description).lower()
        name = name.replace("_", " ").replace("-", " ")
        if obj is basket or not any(item in name for item in fridge_items):
            continue
        for _ in range(3):
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            robot.place_on(basket)
            break
