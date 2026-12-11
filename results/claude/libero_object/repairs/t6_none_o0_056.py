def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant"]

    def find(desc):
        return next((o for o in robot.objects() if o.description == desc), None)

    def basket():
        return next(o for o in robot.objects() if o.category == "basket")

    def in_basket(o):
        b = basket()
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2 and
                o.pos[2] < b.pos[2] + b.size[2] / 2 + 0.05)

    objs = robot.objects()
    b0 = basket()
    items = [o for o in objs if o is not b0 and o.category != "basket"
             and any(k in o.description.lower() for k in keywords)]
    gx, gy, _ = robot.gripper_pos()
    # Tall items first, flat items last, so nothing is set down on a flat item.
    items.sort(key=lambda o: (-o.size[2], math.hypot(o.pos[0] - gx, o.pos[1] - gy)))
    descs = [o.description for o in items]

    for _ in range(3):
        pending = [d for d in descs if find(d) is not None and not in_basket(find(d))]
        if not pending:
            break
        for d in pending:
            for _ in range(3):
                o = find(d)
                if o is None or in_basket(o):
                    break
                try:
                    robot.grasp(o)
                    robot.place_on(basket())
                except PrimitiveError:
                    continue
                if in_basket(find(d)):
                    break
