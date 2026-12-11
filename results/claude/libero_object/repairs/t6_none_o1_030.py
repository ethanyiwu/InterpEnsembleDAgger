def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant"]
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    names = [o.description for o in objs if o is not basket
             and any(k in o.description.lower() for k in keywords)]

    def current(desc):
        return next((o for o in robot.objects() if o.description == desc), None)

    def in_basket(o):
        b = current(basket.description) or basket
        return (abs(o.pos[0] - b.pos[0]) <= b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) <= b.size[1] / 2 and
                o.pos[2] < b.pos[2] + b.size[2] / 2 + 0.02)

    for _ in range(3):
        gx, gy, _ = robot.gripper_pos()
        pending = [current(d) for d in names]
        pending = [o for o in pending if o is not None and not in_basket(o)]
        if not pending:
            break
        pending.sort(key=lambda o: math.hypot(o.pos[0] - gx, o.pos[1] - gy))
        for o in pending:
            for _ in range(3):
                try:
                    robot.grasp(o)
                    robot.place_on(current(basket.description) or basket)
                except PrimitiveError:
                    pass
                o = current(o.description)
                if o is None or in_basket(o):
                    break
