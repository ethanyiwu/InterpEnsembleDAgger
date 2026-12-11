def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant"]
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    items = [o for o in objs if o is not basket
             and any(k in o.description.lower() for k in keywords)]
    # Tall items first so flat items don't end up underneath and tip them out.
    items.sort(key=lambda o: -o.size[2])

    def in_basket(desc):
        b = next(o for o in robot.objects() if o.category == "basket")
        cur = next((o for o in robot.objects() if o.description == desc), None)
        if cur is None:
            return False
        return (abs(cur.pos[0] - b.pos[0]) <= b.size[0] / 2 and
                abs(cur.pos[1] - b.pos[1]) <= b.size[1] / 2)

    for o in items:
        for _ in range(4):
            try:
                cur = next(c for c in robot.objects() if c.description == o.description)
                b = next(c for c in robot.objects() if c.category == "basket")
                robot.grasp(cur)
                robot.place_on(b)
            except PrimitiveError:
                pass
            if in_basket(o.description):
                break
