def program(robot):
    dairy_words = ("milk", "cream cheese", "butter", "cheese", "yogurt", "yoghurt",
                   "cream", "pudding", "custard", "kefir")
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")

    def is_dairy(o):
        text = (o.description + " " + o.category).lower().replace("_", " ")
        return any(w in text for w in dairy_words)

    def in_basket(o):
        cur = next((c for c in robot.objects() if c.description == o.description), o)
        b = next((c for c in robot.objects() if c.category == "basket"), basket)
        return (abs(cur.pos[0] - b.pos[0]) <= b.size[0] / 2 and
                abs(cur.pos[1] - b.pos[1]) <= b.size[1] / 2)

    for o in objs:
        if o is basket or not is_dairy(o):
            continue
        for _ in range(3):
            try:
                robot.grasp(o)
                robot.place_on(basket)
            except PrimitiveError:
                continue
            if in_basket(o):
                break
