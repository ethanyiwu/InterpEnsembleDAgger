def program(robot):
    objects = robot.objects()
    basket = [o for o in objects if o.category == "basket"][0]
    dairy_words = {"milk", "cheese", "butter", "cream", "yogurt",
                   "yoghurt", "buttermilk", "kefir", "ghee"}
    alternatives = {"almond", "soy", "oat", "coconut", "cashew",
                    "peanut", "cocoa", "vegan", "nondairy"}

    for obj in objects:
        text = (obj.category + " " + obj.description).lower()
        text = text.replace("_", " ").replace("-", " ")
        words = set(text.split())
        if obj is basket or not words.intersection(dairy_words):
            continue
        if words.intersection(alternatives):
            continue
        if any(p in text for p in ("non dairy", "dairy free", "cream soda")):
            continue
        robot.grasp(obj)
        robot.place_on(basket)
