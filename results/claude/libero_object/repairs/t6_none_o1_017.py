def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant"]

    def in_basket(desc):
        objs = robot.objects()
        b = next(o for o in objs if o.category == "basket")
        o = next((o for o in objs if o.description == desc), None)
        if o is None:
            return False
        return (abs(o.pos[0] - b.pos[0]) <= b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) <= b.size[1] / 2 and
                o.pos[2] < b.pos[2] + b.size[2] / 2 + o.size[2])

    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    items = [o for o in objs if o is not basket
             and any(k in o.description.lower() for k in keywords)]
    # Tall items first so flat boxes don't block them; then nearest first.
    gx, gy, _ = robot.gripper_pos()
    items.sort(key=lambda o: (-o.size[2], math.hypot(o.pos[0] - gx, o.pos[1] - gy)))
    for item in items:
        for _ in range(4):
            if in_basket(item.description):
                break
            cur = next((o for o in robot.objects()
                        if o.description == item.description), item)
            b = next(o for o in robot.objects() if o.category == "basket")
            try:
                robot.grasp(cur)
                robot.place_on(b)
            except PrimitiveError:
                continue
