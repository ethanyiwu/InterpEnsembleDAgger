def program(robot):
    breakfast_words = {"juice", "milk", "cereal", "butter", "cheese", "yogurt",
                       "coffee", "tea", "bread", "toast", "eggs", "egg", "jam",
                       "oatmeal", "oats", "granola", "pancake", "waffle",
                       "bagel", "muffin", "croissant", "honey", "syrup"}
    non_breakfast = {"soup", "sauce", "ketchup", "dressing", "pudding",
                     "tomato", "bbq", "mustard"}
    objs = robot.objects()
    basket = min((o for o in objs if o.category == "basket"),
                 key=lambda b: b.pos[2])

    def is_breakfast(o):
        words = set(o.description.lower().replace("-", " ").split())
        if words & non_breakfast:
            return False
        return o.category == "carton" or bool(words & breakfast_words)

    items = [o for o in objs if o is not basket and is_breakfast(o)]
    bx, by = basket.pos[0], basket.pos[1]
    items.sort(key=lambda o: -math.hypot(o.pos[0] - bx, o.pos[1] - by))
    for o in items:
        for _ in range(3):
            try:
                robot.grasp(o)
                robot.place_on(basket)
                break
            except PrimitiveError:
                pass
