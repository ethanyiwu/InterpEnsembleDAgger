def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant"]

    def find(desc):
        return next((o for o in robot.objects() if o.description == desc), None)

    def in_basket(o, b):
        return (abs(o.pos[0] - b.pos[0]) <= b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) <= b.size[1] / 2 and
                o.pos[2] > b.pos[2] - b.size[2] / 2)

    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    items = [o for o in objs if o is not basket
             and any(k in o.description.lower() for k in keywords)]
    gx, gy, _ = robot.gripper_pos()
    items.sort(key=lambda o: math.hypot(o.pos[0] - gx, o.pos[1] - gy))

    for _ in range(3):
        pending = []
        for it in items:
            o = find(it.description)
            b = find(basket.description) or basket
            if o is not None and not in_basket(o, b):
                pending.append(o)
        if not pending:
            break
        for o in pending:
            for _ in range(3):
                try:
                    robot.grasp(o)
                    robot.place_on(find(basket.description) or basket)
                except PrimitiveError:
                    continue
                cur = find(o.description)
                b = find(basket.description) or basket
                if cur is None or in_basket(cur, b):
                    break
                o = cur
