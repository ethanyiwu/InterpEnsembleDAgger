def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    for obj in objects:
        text = (obj.category + " " + obj.description).lower().replace("_", " ")
        dairy = any(w in text for w in ("milk", "cheese", "butter", "yogurt", "yoghurt", "cream"))
        excluded = any(w in text for w in ("almond", "soy", "oat milk", "coconut", "peanut", "cocoa butter", "cream soda", "non-dairy", "dairy-free"))
        if obj is not basket and dairy and not excluded:
            robot.grasp(obj)
            robot.place_on(basket)
