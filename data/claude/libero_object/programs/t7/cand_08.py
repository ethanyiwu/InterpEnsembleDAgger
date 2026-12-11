def program(robot):
    breakfast_words = {"juice", "milk", "cereal", "butter", "cheese", "yogurt", "coffee",
                       "tea", "bread", "toast", "eggs", "egg", "jam", "oats", "oatmeal",
                       "granola", "pancake", "waffle", "bagel", "muffin", "croissant"}
    objs = robot.objects()
    basket = min((o for o in objs if o.category == "basket"),
                 key=lambda b: b.size[0] * b.size[1])
    items = []
    for o in objs:
        if o.category == "basket":
            continue
        words = set(o.description.lower().replace("-", " ").split())
        if o.category in ("carton", "cereal") or words & breakfast_words:
            items.append(o)
    bx, by = basket.pos[0], basket.pos[1]
    items.sort(key=lambda o: -((o.pos[0] - bx) ** 2 + (o.pos[1] - by) ** 2))
    for o in items:
        for attempt in range(3):
            try:
                robot.grasp(o)
                robot.place_on(basket)
                break
            except PrimitiveError:
                pass
