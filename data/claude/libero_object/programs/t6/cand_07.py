def program(robot):
    breakfast_words = {"milk", "juice", "cereal", "butter", "cheese", "yogurt",
                       "coffee", "tea", "bread", "toast", "egg", "eggs", "jam",
                       "oatmeal", "oats", "granola", "pancake", "waffle",
                       "bagel", "muffin", "croissant", "honey"}
    objs = robot.objects()
    basket = max((o for o in objs if o.category == "basket"),
                 key=lambda o: o.size[0] * o.size[1])

    def is_breakfast(o):
        words = set(o.description.lower().replace("-", " ").split())
        return o.category == "carton" or bool(words & breakfast_words)

    items = [o for o in objs if o is not basket and is_breakfast(o)]
    bx, by, _ = basket.pos
    items.sort(key=lambda o: (o.pos[0] - bx) ** 2 + (o.pos[1] - by) ** 2)

    for o in items:
        attempts = 0
        while attempts < 3:
            attempts += 1
            try:
                robot.grasp(o)
                robot.place_on(basket)
                break
            except PrimitiveError:
                pass
