def program(robot):
    fridge_words = ["cream cheese", "butter", "milk", "juice", "yogurt", "cheese",
                    "egg", "ketchup", "salad dressing", "meat", "fish", "lettuce",
                    "carrot", "tomato sauce"]

    def is_fridge(o):
        d = o.description.lower()
        if o.category in ("basket", "can", "bowl", "plate", "mug", "box"):
            return False
        if "soup" in d or "bbq" in d or "pudding" in d:
            return False
        return any(w in d for w in fridge_words)

    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    targets = [o for o in objs if o is not basket and is_fridge(o)]
    targets.sort(key=lambda o: o.pos[1])

    for o in targets:
        for _ in range(3):
            try:
                robot.grasp(o)
                robot.place_on(basket)
                break
            except PrimitiveError:
                continue
