def program(robot):
    items = robot.objects()
    basket = next(item for item in items if item.category == "basket")
    dairy = {"milk", "cheese", "butter", "yogurt", "yoghurt", "cream", "kefir"}
    alternatives = {"almond", "soy", "oat", "coconut", "peanut", "cocoa"}
    for item in items:
        text = (item.category + " " + item.description).lower()
        text = text.replace("_", " ").replace("-", " ")
        words = set(text.split())
        if item is basket or not words.intersection(dairy):
            continue
        if words.intersection(alternatives) or any(
            phrase in text for phrase in ("non dairy", "dairy free", "cream soda")
        ):
            continue
        robot.grasp(item)
        robot.place_on(basket)
