def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant"]

    def find(desc):
        return next((o for o in robot.objects() if o.description == desc), None)

    def basket():
        return next(o for o in robot.objects() if o.category == "basket")

    def inside(o, b):
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2)

    b = basket()
    items = [o for o in robot.objects() if o.category != "basket"
             and any(k in o.description.lower() for k in keywords)]
    # tall/bulky items first so flat items don't get knocked out
    items.sort(key=lambda o: -o.size[0] * o.size[1] * o.size[2])
    descs = [o.description for o in items]

    for _ in range(3):
        for d in descs:
            for _ in range(3):
                b = basket()
                o = find(d)
                if o is None or inside(o, b):
                    break
                try:
                    robot.grasp(o)
                    robot.place_on(basket())
                except PrimitiveError:
                    continue
                o = find(d)
                if o is not None and inside(o, basket()):
                    break
        b = basket()
        if all(find(d) is None or inside(find(d), b) for d in descs):
            break
