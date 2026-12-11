def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant"]

    def find(desc, fallback):
        return next((o for o in robot.objects() if o.description == desc), fallback)

    def in_basket(o, b):
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2 and
                o.pos[2] > b.pos[2] - b.size[2] / 2 + 0.005)

    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    items = [o for o in objs if o is not basket
             and any(k in o.description.lower() for k in keywords)]
    gx, gy, _ = robot.gripper_pos()
    # Place tall items first so flat items do not prop them up out of the basket.
    items.sort(key=lambda o: (-o.size[2], math.hypot(o.pos[0] - gx, o.pos[1] - gy)))
    for o in items:
        for _ in range(5):
            cur = find(o.description, o)
            b = find(basket.description, basket)
            if in_basket(cur, b):
                break
            try:
                robot.grasp(cur)
                robot.place_on(b)
            except PrimitiveError:
                continue
