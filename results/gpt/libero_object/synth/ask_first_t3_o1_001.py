def program(robot):
    objects = robot.objects()
    basket = next((obj for obj in objects if obj.category == "basket"), None)
    if basket is None:
        return

    dairy = ("milk", "cream", "cheese", "butter", "yogurt", "yoghurt",
             "kefir", "ghee", "curds", "pudding", "custard")
    exclusions = ("non dairy", "nondairy", "dairy free", "vegan", "plant based",
                  "almond", "soy", "oat", "coconut", "cashew", "peanut",
                  "cocoa butter", "apple butter", "soup")
    for obj in objects:
        text = f" {obj.category} {obj.description} ".lower()
        text = text.replace("_", " ").replace("-", " ")
        if (obj is not basket
                and any(word in text for word in dairy)
                and not any(f" {phrase} " in text for phrase in exclusions)):
            robot.grasp(obj)
            robot.place_on(basket)
