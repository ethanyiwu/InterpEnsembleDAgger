def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant"]

    def find(desc):
        return next((o for o in robot.objects() if o.description == desc), None)

    def in_basket(o, b):
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2 and
                o.pos[2] > b.pos[2] - b.size[2] / 2 - 0.005 and
                o.pos[2] < b.pos[2] + b.size[2] / 2 + 0.05)

    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    items = [o for o in objs if o is not basket
             and any(k in o.description.lower() for k in keywords)]
    gx, gy, _ = robot.gripper_pos()
    # Tall items first, flat items last, so nothing tall is set on a flat item.
    items.sort(key=lambda o: (-max(o.size[2], 0.0),
                              math.hypot(o.pos[0] - gx, o.pos[1] - gy)))

    for _ in range(3):
        pending = []
        for it in items:
            o = find(it.description)
            b = find(basket.description) or basket
            if o is not None and not in_basket(o, b):
                pending.append(it)
        if not pending:
            break
        for it in pending:
            for _ in range(3):
                o = find(it.description) or it
                b = find(basket.description) or basket
                try:
                    robot.grasp(o)
                    robot.place_on(b)
                except PrimitiveError:
                    continue
                o = find(it.description)
                if o is None or in_basket(o, find(basket.description) or basket):
                    break
