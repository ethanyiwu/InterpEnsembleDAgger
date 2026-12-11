def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    for obj in objects:
        name = (obj.category + " " + obj.description).lower().replace("_", " ")
        dairy = any(t in name for t in ("milk", "cheese", "butter", "yogurt", "yoghurt", "cream"))
        substitute = any(t in name for t in (
            "peanut", "almond", "soy", "oat", "coconut", "vegan", "non-dairy", "nondairy"
        ))
        if obj is not basket and dairy and not substitute:
            robot.grasp(obj)
            robot.place_on(basket)
