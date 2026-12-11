def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant"]

    def pending():
        objs = robot.objects()
        basket = next(o for o in objs if o.category == "basket")
        bx, by, _ = basket.pos
        hx, hy = basket.size[0] / 2, basket.size[1] / 2

        def inside(o):
            return abs(o.pos[0] - bx) < hx and abs(o.pos[1] - by) < hy

        items = [o for o in objs if o is not basket
                 and any(k in o.description.lower() for k in keywords)
                 and not inside(o)]
        return basket, items

    for _ in range(15):
        basket, items = pending()
        if not items:
            break
        gx, gy, _ = robot.gripper_pos()
        # Tall items first, flat items last, so nothing is set on a flat item.
        o = min(items, key=lambda o: (-round(o.size[2], 2),
                                      math.hypot(o.pos[0] - gx, o.pos[1] - gy)))
        try:
            robot.grasp(o)
            robot.place_on(basket)
        except PrimitiveError:
            continue
