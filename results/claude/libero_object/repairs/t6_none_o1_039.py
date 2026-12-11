def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant"]

    def find(desc):
        return next((o for o in robot.objects() if o.description == desc), None)

    def in_basket(desc):
        o, b = find(desc), find(basket_desc)
        if o is None or b is None:
            return False
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2
                and abs(o.pos[1] - b.pos[1]) < b.size[1] / 2)

    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    basket_desc = basket.description
    items = [o for o in objs if o is not basket
             and any(k in o.description.lower() for k in keywords)]
    # Tall items first so they stand upright in the empty basket; flat boxes go on top.
    gx, gy, _ = robot.gripper_pos()
    items.sort(key=lambda o: (-o.size[2], math.hypot(o.pos[0] - gx, o.pos[1] - gy)))
    for item in items:
        desc = item.description
        for _ in range(4):
            if in_basket(desc):
                break
            o = find(desc)
            if o is None:
                break
            try:
                robot.grasp(o)
                robot.place_on(find(basket_desc))
            except PrimitiveError:
                continue
