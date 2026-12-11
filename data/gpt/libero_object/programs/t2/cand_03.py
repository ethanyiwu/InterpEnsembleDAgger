def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    for obj in objects:
        text = (obj.category + " " + obj.description).lower().replace("_", " ")
        dairy = any(s in text for s in ("milk", "cheese", "butter", "yogurt", "yoghurt", "cream"))
        excluded = any(s in text for s in (
            "almond", "soy", "oat milk", "coconut", "peanut", "cocoa butter",
            "non-dairy", "nondairy", "dairy-free", "vegan", "cream of"
        ))
        if obj is not basket and dairy and not excluded:
            robot.grasp(obj)
            robot.place_on(basket)
