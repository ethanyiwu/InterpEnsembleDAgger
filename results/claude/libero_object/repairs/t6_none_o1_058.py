def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant"]

    def fresh(o):
        return next((p for p in robot.objects() if p.description == o.description), o)

    def inside(o, b):
        return (abs(o.pos[0] - b.pos[0]) <= b.size[0] / 2
                and abs(o.pos[1] - b.pos[1]) <= b.size[1] / 2
                and o.pos[2] - o.size[2] / 2 <= b.pos[2] + b.size[2] / 2)

    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    items = [o for o in objs if o is not basket
             and any(k in o.description.lower() for k in keywords)]
    # tall items first so they stand upright on the basket floor
    items.sort(key=lambda o: -o.size[2])
    for o in items:
        for _ in range(4):
            try:
                robot.grasp(fresh(o))
                robot.place_on(fresh(basket))
            except PrimitiveError:
                continue
            if inside(fresh(o), fresh(basket)):
                break
