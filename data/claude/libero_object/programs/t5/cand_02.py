def program(robot):
    fridge_words = ("milk", "cheese", "butter", "juice", "yogurt", "egg", "cream",
                    "meat", "chicken", "fish", "lettuce", "salad", "pudding")
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    targets = [o for o in objs
               if o is not basket and o.category != "can"
               and any(w in o.description.lower() for w in fridge_words)]
    for o in targets:
        for _ in range(3):
            try:
                robot.grasp(o)
                robot.place_on(basket)
                break
            except PrimitiveError:
                continue
