def program(robot):
    dairy_words = ("milk", "butter", "cheese", "cream", "yogurt", "yoghurt", "dairy")
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket" or "basket" in o.description)
    dairy = [o for o in objs if o is not basket and
             any(w in (o.description + " " + o.category).lower() for w in dairy_words)]
    for o in dairy:
        for _ in range(3):
            try:
                robot.grasp(o)
                break
            except PrimitiveError:
                continue
        else:
            continue
        robot.place_on(basket)
