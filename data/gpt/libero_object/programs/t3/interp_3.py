def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    for obj in objects:
        name = (obj.category + " " + obj.description).lower()
        dairy = any(w in name for w in (
            "milk", "cheese", "butter", "yogurt", "yoghurt",
            "cream", "kefir", "ghee"
        ))
        substitute = any(w in name for w in (
            "almond", "soy", "oat", "coconut", "peanut", "cocoa",
            "vegan", "non-dairy", "nondairy", "plant", "soup", "shaving"
        ))
        inside = all(
            abs(obj.pos[i] - basket.pos[i]) <= basket.size[i] / 2
            for i in range(3)
        )
        if obj is not basket and dairy and not substitute and not inside:
            robot.grasp(obj)
            robot.place_on(basket)
