def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant"]
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    items = [o for o in objs if o is not basket
             and any(k in o.description.lower() for k in keywords)]

    def in_basket(desc):
        b = next(o for o in robot.objects() if o.category == "basket")
        o = next((o for o in robot.objects() if o.description == desc), None)
        if o is None:
            return False
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2)

    # Tall/bulky items first so flat boxes end up on top and don't get displaced.
    items.sort(key=lambda o: -o.size[2])
    for o in items:
        for _ in range(4):
            cur = next((c for c in robot.objects() if c.description == o.description), o)
            try:
                robot.grasp(cur)
                b = next(c for c in robot.objects() if c.category == "basket")
                robot.place_on(b)
            except PrimitiveError:
                continue
            if in_basket(o.description):
                break
    # Final pass: re-place anything that fell out.
    for o in items:
        if not in_basket(o.description):
            for _ in range(3):
                cur = next((c for c in robot.objects() if c.description == o.description), o)
                try:
                    robot.grasp(cur)
                    robot.place_on(next(c for c in robot.objects() if c.category == "basket"))
                except PrimitiveError:
                    continue
                if in_basket(o.description):
                    break
