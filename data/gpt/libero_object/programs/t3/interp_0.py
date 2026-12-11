def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    dairy = ("milk", "cream", "cheese", "butter", "yogurt",
             "yoghurt", "kefir", "ghee", "curds")
    exclusions = ("non dairy", "dairy free", "vegan", "plant based",
                  "almond", "soy", "oat", "coconut", "cashew",
                  "peanut", "cocoa butter", "apple butter", "soup")
    for obj in objects:
        text = (obj.category + " " + obj.description).lower()
        text = text.replace("_", " ").replace("-", " ")
        if (obj is not basket
                and any(word in text for word in dairy)
                and not any(word in text for word in exclusions)):
            robot.grasp(obj)
            robot.place_on(basket)
