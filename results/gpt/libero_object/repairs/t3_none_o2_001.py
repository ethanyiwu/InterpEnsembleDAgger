def program(robot):
    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
    dairy = ("milk", "cheese", "butter", "yogurt", "yoghurt", "cream", "pudding")
    excluded = ("almond", "soy", "oat milk", "coconut", "peanut",
                "cocoa butter", "cream soda", "non-dairy", "dairy-free")

    for obj in objects:
        text = (obj.category + " " + obj.description).lower().replace("_", " ")
        if obj is not basket and any(w in text for w in dairy) and not any(w in text for w in excluded):
            robot.grasp(obj)
            robot.place_on(basket)
