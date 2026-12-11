def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant"]
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    items = [o for o in objs if o is not basket
             and any(k in o.description.lower() for k in keywords)]
    # Tall items first so flat items don't block them inside the basket.
    items.sort(key=lambda o: -o.size[2])

    def fresh(o):
        for c in robot.objects():
            if c.description == o.description:
                return c
        return o

    def in_basket(o):
        b = fresh(basket)
        o = fresh(o)
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2)

    for o in items:
        for _ in range(4):
            if in_basket(o):
                break
            try:
                robot.grasp(fresh(o))
                robot.place_on(fresh(basket))
            except PrimitiveError:
                continue
