def program(robot):
    breakfast_cats = {"carton", "cereal", "milk", "bread", "egg", "yogurt"}
    breakfast_words = {"juice", "milk", "cereal", "butter", "cheese", "yogurt",
                       "coffee", "tea", "bread", "toast", "eggs", "egg", "jam",
                       "oats", "oatmeal", "granola", "pancake", "waffle",
                       "bagel", "muffin", "croissant", "honey", "syrup"}
    objs = robot.objects()
    basket = min((o for o in objs if o.category == "basket"),
                 key=lambda o: o.size[0] * o.size[1], default=None)
    if basket is None:
        return

    def is_breakfast(o):
        words = set(o.description.lower().replace("-", " ").split())
        return o.category in breakfast_cats or bool(words & breakfast_words)

    pending = [o for o in objs if o is not basket and is_breakfast(o)]
    # Move farthest-from-basket items first so nothing is blocked near the basket.
    pending.sort(key=lambda o: -math.dist(o.pos[:2], basket.pos[:2]))
    for o in pending:
        attempts = 0
        while attempts < 3:
            attempts += 1
            try:
                robot.grasp(o)
                robot.place_on(basket)
                break
            except PrimitiveError:
                pass
