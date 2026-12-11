def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    for obj in objects:
        name = (obj.category + " " + obj.description).lower().replace("_", " ")
        dairy = ("milk", "butter", "cheese", "yogurt", "yoghurt",
                 "cream", "kefir")
        exclusions = ("almond", "soy", "oat milk", "coconut", "peanut",
                      "cocoa butter", "vegan", "non-dairy", "nondairy",
                      "cream of", "ice cream cone")
        if obj is not basket and any(s in name for s in dairy):
            if not any(s in name for s in exclusions):
                robot.grasp(obj)
                robot.place_on(basket)
