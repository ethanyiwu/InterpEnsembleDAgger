def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant"]
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    items = [o for o in objs if o is not basket
             and any(k in o.description.lower() for k in keywords)]
    gx, gy, _ = robot.gripper_pos()
    # Place tall items first so flat items go on top and don't block/topple them
    items.sort(key=lambda o: (-o.size[2], math.hypot(o.pos[0] - gx, o.pos[1] - gy)))

    def current(desc):
        return next((o for o in robot.objects() if o.description == desc), None)

    def in_basket(o):
        b = current(basket.description) or basket
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2)

    for item in items:
        for _ in range(3):
            o = current(item.description) or item
            if in_basket(o):
                break
            try:
                robot.grasp(o)
                robot.place_on(current(basket.description) or basket)
            except PrimitiveError:
                continue
            o = current(item.description)
            if o is not None and in_basket(o):
                break
