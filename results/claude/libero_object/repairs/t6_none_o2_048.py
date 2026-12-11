def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant"]

    def find(desc):
        return next((o for o in robot.objects() if o.description == desc), None)

    def in_basket(o, b):
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2 and
                o.pos[2] > b.pos[2] - b.size[2] / 2)

    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    items = [o for o in objs if o is not basket
             and any(k in o.description.lower() for k in keywords)]
    gx, gy, _ = robot.gripper_pos()
    items.sort(key=lambda o: (-o.size[2], math.hypot(o.pos[0] - gx, o.pos[1] - gy)))
    pending = [o.description for o in items]
    for _ in range(3):
        remaining = []
        for desc in pending:
            done = False
            for _ in range(3):
                o, b = find(desc), find(basket.description)
                if o is None or b is None:
                    break
                if in_basket(o, b):
                    done = True
                    break
                try:
                    robot.grasp(o)
                    robot.place_on(b)
                except PrimitiveError:
                    continue
            o, b = find(desc), find(basket.description)
            if not done and o is not None and b is not None and not in_basket(o, b):
                remaining.append(desc)
        pending = remaining
        if not pending:
            break
