def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant"]
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    items = [o for o in objs if o is not basket
             and any(k in o.description.lower() for k in keywords)]
    # Place taller items first so flat items don't get knocked out
    items.sort(key=lambda o: -o.size[2])

    def current(o):
        return next((c for c in robot.objects() if c.description == o.description), o)

    def in_basket(o):
        b = current(basket)
        c = current(o)
        return (abs(c.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(c.pos[1] - b.pos[1]) < b.size[1] / 2)

    for _ in range(3):
        for o in items:
            for _ in range(3):
                if in_basket(o):
                    break
                try:
                    robot.grasp(current(o))
                    robot.place_on(current(basket))
                except PrimitiveError:
                    continue
        if all(in_basket(o) for o in items):
            break
