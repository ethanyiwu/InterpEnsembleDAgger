def program(robot):
    fridge_words = ["milk", "butter", "cream cheese", "cheese", "yogurt", "juice",
                    "ketchup", "salad dressing", "egg", "meat", "fish", "lettuce"]

    def is_fridge(o):
        if o.category in ("basket", "can", "bowl", "plate", "mug", "box"):
            return False
        d = o.description.lower()
        return any(w in d for w in fridge_words)

    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    targets = sorted((o for o in objs if o is not basket and is_fridge(o)),
                     key=lambda o: o.pos[1])

    for o in targets:
        for _ in range(3):
            try:
                robot.grasp(o)
                robot.place_on(basket)
                break
            except Exception:
                continue
