def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant"]

    def find(desc):
        return next(o for o in robot.objects() if o.description == desc)

    def in_basket(o, b):
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2
                and abs(o.pos[1] - b.pos[1]) < b.size[1] / 2
                and o.pos[2] < b.pos[2] + b.size[2] / 2 + 0.02)

    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    items = [o for o in objs if o.category != "basket"
             and any(k in o.description.lower() for k in keywords)]
    # Tall items first so flat items don't end up underneath and tip them over.
    items.sort(key=lambda o: -o.size[2])
    for item in items:
        desc = item.description
        for _ in range(3):
            try:
                o = find(desc)
                b = next(x for x in robot.objects() if x.category == "basket")
                if in_basket(o, b):
                    break
                robot.grasp(o)
                robot.place_on(b)
            except PrimitiveError:
                continue
