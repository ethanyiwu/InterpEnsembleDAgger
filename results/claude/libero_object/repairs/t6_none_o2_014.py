def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant"]

    def current(desc):
        return next((o for o in robot.objects() if o.description == desc), None)

    def get_basket():
        return next(o for o in robot.objects() if o.category == "basket")

    def in_basket(o, b):
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2
                and abs(o.pos[1] - b.pos[1]) < b.size[1] / 2
                and o.pos[2] < b.pos[2] + b.size[2] / 2)

    objs = robot.objects()
    basket = get_basket()
    items = [o for o in objs if o.category != "basket"
             and any(k in o.description.lower() for k in keywords)]
    gx, gy, _ = robot.gripper_pos()
    # tall items first so flat items don't get covered/knocked out
    items.sort(key=lambda o: (-o.size[2], math.hypot(o.pos[0] - gx, o.pos[1] - gy)))
    for o in items:
        for _ in range(4):
            cur = current(o.description)
            basket = get_basket()
            if cur is None or in_basket(cur, basket):
                break
            try:
                robot.grasp(cur)
                robot.place_on(basket)
            except PrimitiveError:
                continue
