def program(robot):
    fridge_words = ["milk", "juice", "butter", "cheese", "yogurt", "egg", "cream",
                    "meat", "fish", "lettuce", "vegetable", "fruit", "pudding"]
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    for o in objs:
        if o is basket:
            continue
        text = (o.description + " " + o.category).lower()
        if any(w in text for w in fridge_words):
            for _ in range(3):
                try:
                    robot.grasp(o)
                    robot.place_on(basket)
                    break
                except PrimitiveError:
                    continue
