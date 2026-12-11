def program(robot):
    dairy_words = ("milk", "cheese", "butter", "yogurt", "yoghurt", "cream", "pudding")
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")

    def is_dairy(o):
        text = (o.description + " " + o.category).lower().replace("_", " ")
        return any(w in text for w in dairy_words)

    def dist(o):
        return math.hypot(o.pos[0] - basket.pos[0], o.pos[1] - basket.pos[1])

    items = sorted((o for o in objs if o is not basket and is_dairy(o)), key=dist, reverse=True)
    for o in items:
        for _ in range(3):
            try:
                robot.grasp(o)
                robot.place_on(basket)
                break
            except PrimitiveError:
                continue
