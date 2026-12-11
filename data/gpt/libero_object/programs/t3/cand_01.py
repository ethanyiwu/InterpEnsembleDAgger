def program(robot):
    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
    for obj in objects:
        words = set((obj.category + " " + obj.description).lower().replace("_", " ").split())
        dairy = {"milk", "cheese", "butter", "cream", "yogurt", "yoghurt", "kefir"}
        alternatives = {"almond", "soy", "oat", "coconut", "peanut", "vegan", "non-dairy"}
        if words & dairy and not words & alternatives:
            robot.grasp(obj)
            robot.place_on(basket)
