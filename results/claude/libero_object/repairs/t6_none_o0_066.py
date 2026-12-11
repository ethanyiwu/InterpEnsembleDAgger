def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant"]

    def get_basket():
        return next(o for o in robot.objects() if o.category == "basket")

    def find(desc):
        return next((o for o in robot.objects() if o.description == desc), None)

    def inside(o, b):
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2
                and abs(o.pos[1] - b.pos[1]) < b.size[1] / 2
                and o.pos[2] - o.size[2] / 2 < b.pos[2] + b.size[2] / 2)

    basket = get_basket()
    items = [o for o in robot.objects() if o.category != "basket"
             and any(k in o.description.lower() for k in keywords)]
    gx, gy, _ = robot.gripper_pos()
    # Tall items first so they stand on the basket floor; flat items go last on top.
    items.sort(key=lambda o: (-o.size[2], math.hypot(o.pos[0] - gx, o.pos[1] - gy)))

    for item in items:
        desc = item.description
        for _ in range(4):
            o = find(desc)
            basket = get_basket()
            if o is None or inside(o, basket):
                break
            try:
                robot.grasp(o)
                robot.place_on(basket)
            except PrimitiveError:
                continue
