def program(robot):
    objects = robot.objects()
    basket = next((obj for obj in objects if obj.category == "basket"), None)
    if basket is None:
        return

    fridge_items = (
        "milk", "cheese", "butter", "juice", "yogurt", "yoghurt",
        "egg", "eggs", "sour cream", "tofu", "hummus", "pudding cup",
        "bbq sauce", "barbecue sauce", "salad dressing", "ranch dressing",
        "ketchup", "mustard", "mayonnaise", "relish",
    )
    for obj in objects:
        name = " " + obj.description.lower().replace("-", " ") + " "
        if not any(f" {item} " in name for item in fridge_items):
            continue
        for _ in range(3):
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            robot.place_on(basket)
            break
