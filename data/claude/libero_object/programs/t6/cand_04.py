def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt", "yoghurt",
                "bread", "egg", "coffee", "tea", "jam", "jelly", "oat", "granola", "waffle",
                "pancake", "syrup", "bagel", "croissant", "muffin", "toast", "honey", "banana"]
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    items = [o for o in objs if o is not basket and
             any(k in o.description.lower() for k in keywords)]
    items.sort(key=lambda o: math.hypot(o.pos[0] - basket.pos[0], o.pos[1] - basket.pos[1]))
    for o in items:
        for _ in range(3):
            try:
                robot.grasp(o)
                robot.place_on(basket)
                break
            except PrimitiveError:
                continue
