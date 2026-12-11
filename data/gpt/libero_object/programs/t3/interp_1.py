def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    dairy = ("milk", "cheese", "butter", "cream", "yogurt", "yoghurt",
             "kefir", "custard", "ranch", "caesar", "alfredo",
             "salad dressing")
    exclusions = ("dairy-free", "dairy free", "non-dairy", "nondairy",
                  "vegan", "almond milk", "soy milk", "oat milk",
                  "coconut milk", "coconut cream", "peanut butter",
                  "almond butter", "cocoa butter")
    for obj in objects:
        name = (obj.category + " " + obj.description).lower().replace("_", " ")
        if obj is basket or any(term in name for term in exclusions):
            continue
        if any(term in name for term in dairy):
            robot.grasp(obj)
            robot.place_on(basket)
