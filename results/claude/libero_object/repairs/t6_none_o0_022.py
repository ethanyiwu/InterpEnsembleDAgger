def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant"]

    def fresh(o):
        return next((p for p in robot.objects() if p.description == o.description), o)

    def in_basket(o, b):
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2)

    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    items = [o for o in objs if o is not basket
             and any(k in o.description.lower() for k in keywords)]
    # Larger/taller items first so small flat boxes rest on top instead of
    # tall cartons being stacked on a pile and tipping out.
    items.sort(key=lambda o: -(o.size[2] * o.size[0] * o.size[1]))
    for o in items:
        for _ in range(4):
            cur, b = fresh(o), fresh(basket)
            if in_basket(cur, b):
                break
            try:
                robot.grasp(cur)
                robot.place_on(b)
            except PrimitiveError:
                continue
