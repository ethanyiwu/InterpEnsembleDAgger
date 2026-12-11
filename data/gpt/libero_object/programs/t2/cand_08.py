def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    dairy_names = {"milk", "cheese", "butter", "yogurt", "yoghurt", "cream"}
    alternatives = {"almond", "soy", "oat", "coconut", "peanut", "cashew"}
    for obj in objects:
        words = set((obj.description + " " + obj.category).lower()
                    .replace("_", " ").replace("-", " ").split())
        if obj is basket or not words.intersection(dairy_names):
            continue
        if words.intersection(alternatives) or {"cocoa", "soda"} & words:
            continue
        if {"non", "dairy"} <= words or {"dairy", "free"} <= words:
            continue
        robot.grasp(obj)
        robot.place_on(basket)
