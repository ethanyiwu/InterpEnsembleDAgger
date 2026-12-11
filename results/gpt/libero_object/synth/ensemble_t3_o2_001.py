def program(robot):
    objects = robot.objects()
    basket = next((obj for obj in objects if obj.category == "basket"), None)
    if basket is None:
        return

    dairy = {"milk", "cheese", "butter", "yogurt", "yoghurt", "cream",
             "pudding", "custard", "kefir", "ghee"}
    for obj in objects:
        if obj.category == "basket":
            continue
        text = " " + (obj.category + " " + obj.description).lower().replace("_", " ").replace("-", " ") + " "
        if dairy.intersection(text.split()) and not any(
            phrase in text for phrase in ("non dairy", "dairy free", "almond milk",
                "soy milk", "oat milk", "coconut milk", "peanut butter",
                "cocoa butter", "cream soda", "cream of ")
        ):
            robot.grasp(obj)
            robot.place_on(basket)
