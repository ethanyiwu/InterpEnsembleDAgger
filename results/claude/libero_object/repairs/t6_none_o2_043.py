def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant"]

    def get_basket():
        return next(o for o in robot.objects() if o.category == "basket")

    def find(desc):
        return next((o for o in robot.objects() if o.description == desc), None)

    def in_basket(desc):
        o, b = find(desc), get_basket()
        if o is None:
            return False
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2 and
                o.pos[2] > b.pos[2] - b.size[2] / 2)

    basket = get_basket()
    gx, gy, _ = robot.gripper_pos()
    items = [o for o in robot.objects() if o is not basket and o.category != "basket"
             and any(k in o.description.lower() for k in keywords)]
    items.sort(key=lambda o: math.hypot(o.pos[0] - gx, o.pos[1] - gy))
    descs = [o.description for o in items]

    for _ in range(5):
        pending = [d for d in descs if not in_basket(d)]
        if not pending:
            break
        for d in pending:
            o = find(d)
            if o is None:
                continue
            try:
                robot.grasp(o)
                robot.place_on(get_basket())
            except PrimitiveError:
                continue
