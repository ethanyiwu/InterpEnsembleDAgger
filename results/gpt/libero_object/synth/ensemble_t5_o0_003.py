def program(robot):
    objects = robot.objects()
    basket = next((obj for obj in objects if obj.category == "basket"), None)
    if basket is None:
        return

    chilled = (
        "milk", "buttermilk", "cheese", "butter", "juice", "yogurt",
        "yoghurt", "eggs", "sour cream", "heavy cream", "salad dressing",
        "ketchup", "mayonnaise", "pudding cup",
    )
    pantry = (
        "peanut butter", "almond butter", "powdered milk", "condensed milk",
        "evaporated milk", "shelf stable", "pudding mix",
    )
    for obj in objects:
        if obj.category in ("basket", "can"):
            continue
        name = " " + (obj.category + " " + obj.description).lower().replace("_", " ").replace("-", " ") + " "
        if any(f" {item} " in name for item in pantry):
            continue
        if any(f" {item} " in name for item in chilled):
            for _ in range(3):
                try:
                    robot.grasp(obj)
                except PrimitiveError:
                    continue
                robot.place_on(basket)
                break
