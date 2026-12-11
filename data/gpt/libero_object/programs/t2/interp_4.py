def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")

    def is_dairy(obj):
        text = (obj.category + " " + obj.description).lower()
        text = text.replace("_", " ").replace("-", " ")
        exclusions = (
            "vegan", "non dairy", "nondairy", "dairy free",
            "almond milk", "oat milk", "soy milk", "coconut milk",
            "peanut butter", "almond butter", "cocoa butter",
        )
        if any(term in text for term in exclusions):
            return False
        words = set(text.split())
        return bool(words & {
            "milk", "buttermilk", "butter", "cheese", "yogurt",
            "yoghurt", "kefir", "paneer", "ghee", "skyr", "quark",
        }) or ("cream" in words and not words & {"soup", "sauce", "soda"})

    for obj in sorted(
        (o for o in objects if is_dairy(o)),
        key=lambda o: o.size[2],
        reverse=True,
    ):
        robot.grasp(obj)
        robot.place_on(basket)
