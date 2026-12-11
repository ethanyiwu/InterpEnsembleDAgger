def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category.lower() == "basket")
    dairy = {
        "milk", "buttermilk", "cheese", "butter", "cream", "creamer",
        "yogurt", "yoghurt", "kefir", "ghee", "margarine", "paneer",
        "quark", "skyr", "labneh", "ricotta", "mozzarella", "cheddar"
    }
    for obj in objects:
        if obj is basket:
            continue
        name = (obj.category + " " + obj.description).lower()
        words = set(name.replace("_", " ").replace("-", " ").split())
        if not words.intersection(dairy):
            continue
        if any(p in name for p in (
            "peanut butter", "almond butter", "cashew butter",
            "apple butter", "cocoa butter", "butter beans",
            "cream of", "cream soda", "milk chocolate"
        )):
            continue
        for attempt in range(3):
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            robot.place_on(basket)
            break
