def program(robot):
    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
    dairy = ("milk", "cheese", "butter", "yogurt", "yoghurt", "cream", "pudding")
    excluded = ("almond milk", "soy milk", "oat milk", "coconut milk",
                "peanut butter", "cocoa butter", "cream soda", "non dairy",
                "dairy free", "vegan", "plant based")

    for obj in sorted(objects, key=lambda obj: (obj.description.lower(), obj.pos)):
        text = (obj.category + " " + obj.description).lower().replace("_", " ").replace("-", " ")
        if obj is not basket and any(word in text for word in dairy) and not any(
            phrase in text for phrase in excluded
        ):
            robot.grasp(obj)
            robot.place_on(basket)
