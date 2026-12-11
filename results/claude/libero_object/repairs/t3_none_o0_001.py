def program(robot):
    dairy_words = ("milk", "cream cheese", "butter", "cheese", "yogurt", "yoghurt",
                   "cream", "pudding", "custard", "kefir", "ghee")
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")

    def is_dairy(o):
        text = (o.description + " " + o.category).lower().replace("_", " ")
        return any(w in text for w in dairy_words)

    for o in objs:
        if o is basket or not is_dairy(o):
            continue
        for _ in range(3):
            try:
                robot.grasp(o)
                robot.place_on(basket)
                break
            except PrimitiveError:
                continue
