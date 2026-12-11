def program(robot):
    dairy_tokens = {"milk", "butter", "cheese", "yogurt", "yoghurt", "cream", "dairy"}
    objs = robot.objects()
    basket = min((o for o in objs if o.category == "basket"),
                 key=lambda b: b.size[0] * b.size[1])

    def tokens(o):
        return set(o.description.lower().split()) | set(o.category.lower().split("_"))

    items = [o for o in objs if o is not basket and tokens(o) & dairy_tokens]
    items.sort(key=lambda o: math.hypot(o.pos[0] - basket.pos[0], o.pos[1] - basket.pos[1]))

    for o in items:
        for _ in range(3):
            try:
                robot.grasp(o)
                robot.place_on(basket)
                break
            except PrimitiveError:
                pass
