def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant"]
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    items = [o for o in objs if o is not basket
             and any(k in o.description.lower() for k in keywords)]
    # tall items first so flat items don't form a stack that tall items topple off
    items.sort(key=lambda o: -o.size[2])

    def current(desc):
        return next((o for o in robot.objects() if o.description == desc), None)

    def in_basket(o):
        b = current(basket.description) or basket
        return (abs(o.pos[0] - b.pos[0]) <= b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) <= b.size[1] / 2)

    for o in items:
        for _ in range(4):
            cur = current(o.description) or o
            if in_basket(cur):
                break
            try:
                robot.grasp(cur)
                robot.place_on(current(basket.description) or basket)
            except PrimitiveError:
                continue
