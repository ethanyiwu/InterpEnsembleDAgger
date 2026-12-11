def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant"]
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    items = [o for o in objs if o is not basket
             and any(k in o.description.lower() for k in keywords)]

    def current(desc):
        return next((o for o in robot.objects() if o.description == desc), None)

    def in_basket(desc):
        o, b = current(desc), current(basket.description)
        if o is None or b is None:
            return False
        return (abs(o.pos[0] - b.pos[0]) <= b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) <= b.size[1] / 2 and
                o.pos[2] <= b.pos[2] + b.size[2] / 2)

    # place taller items first so flat items don't end up underneath them
    gx, gy, _ = robot.gripper_pos()
    items.sort(key=lambda o: (-o.size[2], math.hypot(o.pos[0] - gx, o.pos[1] - gy)))

    for _ in range(3):
        pending = [o for o in items if not in_basket(o.description)]
        if not pending:
            break
        for o in pending:
            for _ in range(3):
                try:
                    cur = current(o.description) or o
                    robot.grasp(cur)
                    robot.place_on(current(basket.description) or basket)
                except PrimitiveError:
                    continue
                if in_basket(o.description):
                    break
