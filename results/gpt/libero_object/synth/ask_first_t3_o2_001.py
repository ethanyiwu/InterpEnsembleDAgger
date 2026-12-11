def program(robot):
    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
    dairy = ("milk", "cream", "cheese", "butter", "yogurt", "yoghurt",
             "kefir", "ghee", "curds", "pudding", "custard")
    exclusions = ("non dairy", "nondairy", "dairy free", "vegan", "plant based",
                  "almond", "soy", "oat", "coconut", "cashew", "peanut",
                  "cocoa butter", "apple butter", "soup")
    for obj in objects:
        text = " " + (obj.category + " " + obj.description).lower().replace(
            "_", " ").replace("-", " ") + " "
        if (obj is not basket
                and any(f" {word} " in text for word in dairy)
                and not any(f" {word} " in text for word in exclusions)):
            robot.grasp(obj)
            robot.place_on(basket)
