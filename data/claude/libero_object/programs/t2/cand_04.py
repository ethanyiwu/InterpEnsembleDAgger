def program(robot):
    dairy_words = ("milk", "butter", "cheese", "cream", "yogurt", "yoghurt", "dairy")
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    for o in objs:
        text = (o.description + " " + o.category).lower()
        if o is basket or not any(w in text for w in dairy_words):
            continue
        for _ in range(3):
            try:
                robot.grasp(o)
                robot.place_on(basket)
                break
            except PrimitiveError:
                continue
