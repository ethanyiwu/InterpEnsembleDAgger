def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant"]

    def scene():
        objs = robot.objects()
        basket = next(o for o in objs if o.category == "basket")
        items = [o for o in objs if o is not basket
                 and any(k in o.description.lower() for k in keywords)]
        return basket, items

    def in_basket(o, b):
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2)

    def pending():
        basket, items = scene()
        return basket, [o for o in items if not in_basket(o, basket)]

    for _ in range(4):
        basket, items = pending()
        if not items:
            break
        gx, gy, _ = robot.gripper_pos()
        # tall items first so flat items don't get covered/knocked out
        items.sort(key=lambda o: (-o.size[2], math.hypot(o.pos[0] - gx, o.pos[1] - gy)))
        for o in items:
            desc = o.description
            for _ in range(3):
                try:
                    robot.grasp(o)
                    robot.place_on(basket)
                except PrimitiveError:
                    pass
                basket, rest = pending()
                cur = next((x for x in rest if x.description == desc), None)
                if cur is None:
                    break
                o = cur
