def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    dairy_categories = {"milk", "cheese", "cream_cheese", "butter", "yogurt", "yoghurt", "cream"}
    for obj in objects:
        name = obj.description.lower().replace("-", " ").replace("_", " ")
        words = set(name.split())
        alternative = words & {"almond", "soy", "oat", "coconut", "peanut", "vegan"}
        excluded = alternative or any(
            phrase in name
            for phrase in ("non dairy", "dairy free", "cocoa butter", "cream soda")
        )
        dairy = obj.category.lower() in dairy_categories or words & dairy_categories
        if obj is not basket and dairy and not excluded:
            robot.grasp(obj)
            robot.place_on(basket)
