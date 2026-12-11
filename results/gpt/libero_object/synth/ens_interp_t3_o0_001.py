def program(robot):
    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
    dairy = {"milk", "cheese", "butter", "yogurt", "yoghurt", "cream",
             "pudding", "custard", "kefir", "ghee"}
    excluded = ("almond milk", "soy milk", "oat milk", "coconut milk",
                "peanut butter", "cocoa butter", "cream soda",
                "non dairy", "dairy free", "plant based", "vegan")
    for obj in objects:
        text = obj.description.lower().replace("_", " ").replace("-", " ")
        if obj is not basket and dairy.intersection(text.split()) and not any(
            phrase in text for phrase in excluded
        ):
            robot.grasp(obj)
            robot.place_on(basket)
