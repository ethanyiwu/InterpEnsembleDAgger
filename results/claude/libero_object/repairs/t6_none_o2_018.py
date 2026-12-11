def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant"]

    def fresh(o):
        return next((x for x in robot.objects() if x.description == o.description), o)

    def inside(o, b):
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2
                and abs(o.pos[1] - b.pos[1]) < b.size[1] / 2
                and o.pos[2] + o.size[2] / 2 < b.pos[2] + b.size[2] / 2 + 0.02)

    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    items = [o for o in objs if o is not basket
             and any(k in o.description.lower() for k in keywords)]
    # Tall items first so flat items don't end up underneath them.
    items.sort(key=lambda o: -o.size[2])
    for _ in range(2):
        for o in items:
            for _ in range(3):
                o, basket = fresh(o), fresh(basket)
                if inside(o, basket):
                    break
                try:
                    robot.grasp(o)
                    robot.place_on(basket)
                except PrimitiveError:
                    continue
