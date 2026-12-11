def program(robot):
    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
    dairy_names = {"milk", "cheese", "butter", "yogurt", "yoghurt", "cream"}
    alternatives = {"almond", "soy", "oat", "coconut", "cashew", "peanut", "cocoa", "shea"}

    for obj in objects:
        label = (obj.category + " " + obj.description).lower()
        label = label.replace("_", " ").replace("-", " ")
        words = set(label.split())
        if obj is basket or not words.intersection(dairy_names):
            continue
        if words.intersection(alternatives) or any(
            phrase in label for phrase in ("non dairy", "dairy free", "cream soda")
        ):
            continue
        robot.grasp(obj)
        robot.place_on(basket)
