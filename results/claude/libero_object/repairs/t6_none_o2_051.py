def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant"]

    def find(desc):
        return next((o for o in robot.objects() if o.description == desc), None)

    def in_basket(desc):
        o, b = find(desc), find(basket_desc)
        if o is None or b is None:
            return False
        return (abs(o.pos[0] - b.pos[0]) <= b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) <= b.size[1] / 2 and
                o.pos[2] <= b.pos[2] + b.size[2] / 2 + 0.05)

    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    basket_desc = basket.description
    items = [o for o in objs if o is not basket
             and any(k in o.description.lower() for k in keywords)]
    # Place taller items first so smaller ones don't block them.
    items.sort(key=lambda o: -o.size[2])
    for it in items:
        for _ in range(4):
            if in_basket(it.description):
                break
            o = find(it.description)
            b = find(basket_desc)
            if o is None or b is None:
                break
            try:
                robot.grasp(o)
                robot.place_on(b)
            except PrimitiveError:
                continue
