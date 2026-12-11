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

    def in_basket(o):
        b = current(basket.description) or basket
        return (o is not None
                and abs(o.pos[0] - b.pos[0]) < b.size[0] / 2
                and abs(o.pos[1] - b.pos[1]) < b.size[1] / 2
                and o.pos[2] > b.pos[2] - b.size[2] / 2 - 0.01)

    gx, gy, _ = robot.gripper_pos()
    # Tall items first so they stand upright in the empty basket; flat items go on top.
    items.sort(key=lambda o: (-o.size[2], math.hypot(o.pos[0] - gx, o.pos[1] - gy)))
    for o in items:
        for _ in range(4):
            cur = current(o.description) or o
            if in_basket(cur):
                break
            try:
                robot.grasp(cur)
                robot.place_on(current(basket.description) or basket)
            except PrimitiveError:
                continue
            if in_basket(current(o.description)):
                break
