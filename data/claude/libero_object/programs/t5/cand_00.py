def program(robot):
    fridge_words = ("milk", "cheese", "butter", "juice", "yogurt", "yoghurt", "cream", "egg")
    basket = next(o for o in robot.objects() if o.category == "basket")
    for o in robot.objects():
        if o.category == "basket" or o.category == "can":
            continue
        if any(w in o.description.lower() for w in fridge_words):
            for _ in range(3):
                try:
                    robot.grasp(o)
                    robot.place_on(basket)
                    break
                except PrimitiveError:
                    pass
