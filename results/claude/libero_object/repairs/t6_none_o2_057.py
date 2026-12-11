def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant"]
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    items = [o for o in objs if o is not basket
             and any(k in o.description.lower() for k in keywords)]
    # Tall items first so they stand on the basket floor; flat boxes go on top.
    items.sort(key=lambda o: -o.size[2])

    def in_basket(desc):
        cur = {o.description: o for o in robot.objects()}
        b, o = cur.get(basket.description, basket), cur.get(desc)
        if o is None:
            return False
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2)

    for o in items:
        for _ in range(3):
            try:
                cur = next((c for c in robot.objects()
                            if c.description == o.description), o)
                robot.grasp(cur)
                robot.place_on(basket)
            except PrimitiveError:
                continue
            if in_basket(o.description):
                break
