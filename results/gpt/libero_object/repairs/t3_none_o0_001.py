def program(robot):
    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
    dairy = ("milk", "cheese", "butter", "yogurt", "yoghurt", "cream", "pudding")
    excluded = (
        "almond", "soy", "oat milk", "coconut", "peanut",
        "cocoa butter", "cream soda", "non-dairy", "dairy-free",
    )

    for obj in objects:
        if obj is basket:
            continue
        text = (obj.category + " " + obj.description).lower().replace("_", " ")
        if any(word in text for word in dairy) and not any(word in text for word in excluded):
            robot.grasp(obj)
            robot.place_on(basket)
