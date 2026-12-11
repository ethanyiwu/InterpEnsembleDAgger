def program(robot):
    breakfast_words = {"juice", "milk", "cereal", "butter", "cheese", "yogurt",
                       "coffee", "tea", "bread", "toast", "eggs", "egg", "jam",
                       "oatmeal", "oats", "granola", "pancake", "waffle",
                       "bagel", "muffin", "croissant"}

    def is_breakfast(o):
        if o.category in ("carton", "cereal"):
            return True
        tokens = set(o.description.lower().replace("-", " ").split())
        return bool(tokens & breakfast_words)

    objs = robot.objects()
    basket = max((o for o in objs if o.category == "basket"),
                 key=lambda o: o.size[0] * o.size[1])
    bx, by = basket.pos[0], basket.pos[1]
    items = [o for o in objs if o is not basket and is_breakfast(o)]
    items.sort(key=lambda o: -math.hypot(o.pos[0] - bx, o.pos[1] - by))

    for o in items:
        for attempt in range(3):
            try:
                robot.grasp(o)
            except PrimitiveError:
                continue
            try:
                robot.place_on(basket)
                break
            except PrimitiveError:
                continue
