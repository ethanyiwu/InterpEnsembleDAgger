def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant"]
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    items = [o for o in objs if o is not basket
             and any(k in o.description.lower() for k in keywords)]
    # Tall items first so they stand on the basket floor, flat boxes on top/beside.
    items.sort(key=lambda o: -o.size[2])

    def in_basket(desc):
        cur = next((o for o in robot.objects() if o.description == desc), None)
        b = next(o for o in robot.objects() if o.category == "basket")
        if cur is None:
            return False
        return (abs(cur.pos[0] - b.pos[0]) <= b.size[0] / 2 and
                abs(cur.pos[1] - b.pos[1]) <= b.size[1] / 2 and
                cur.pos[2] <= b.pos[2] + b.size[2] / 2 + 0.02)

    for o in items:
        for _ in range(4):
            cur = next((x for x in robot.objects() if x.description == o.description), o)
            try:
                robot.grasp(cur)
                b = next(x for x in robot.objects() if x.category == "basket")
                robot.place_on(b)
            except PrimitiveError:
                continue
            if in_basket(o.description):
                break
