def program(robot):
    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
    dairy = {"milk", "cream", "cheese", "butter", "yogurt", "yoghurt",
             "kefir", "ghee", "curds", "pudding"}
    exclusions = ("non dairy", "nondairy", "dairy free", "vegan", "plant based",
                  "almond", "soy", "oat", "coconut", "cashew", "peanut",
                  "cocoa butter", "apple butter", "soup")

    for obj in objects:
        words = obj.description.lower().replace("-", " ").replace("_", " ").split()
        name = " " + " ".join(words) + " "
        if obj is not basket and dairy.intersection(words) and not any(
            f" {phrase} " in name for phrase in exclusions
        ):
            robot.grasp(obj)
            robot.place_on(basket)
