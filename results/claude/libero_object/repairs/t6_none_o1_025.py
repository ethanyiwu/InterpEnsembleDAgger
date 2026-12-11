def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant"]

    def find(desc):
        return next((o for o in robot.objects() if o.description == desc), None)

    def basket_now():
        return next(o for o in robot.objects() if o.category == "basket")

    def in_basket(o, b):
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2
                and abs(o.pos[1] - b.pos[1]) < b.size[1] / 2
                and o.pos[2] < b.pos[2] + b.size[2] / 2)

    objs = robot.objects()
    basket = basket_now()
    items = [o for o in objs if o.category != "basket"
             and any(k in o.description.lower() for k in keywords)]
    # Big/tall items first so small flat ones go on top and don't get crushed or knocked out
    items.sort(key=lambda o: -(o.size[0] * o.size[1] * o.size[2]))
    descs = [o.description for o in items]

    for _ in range(3):
        for d in descs:
            for _ in range(3):
                o, b = find(d), basket_now()
                if o is None or in_basket(o, b):
                    break
                try:
                    robot.grasp(o)
                    robot.place_on(b)
                except PrimitiveError:
                    continue
        b = basket_now()
        if all(find(d) is None or in_basket(find(d), b) for d in descs):
            break
