def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant"]
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    items = [o for o in objs if o is not basket
             and any(k in o.description.lower() for k in keywords)]
    gx, gy, _ = robot.gripper_pos()

    def height(o):
        return max(o.size[2], 2 * o.pos[2])

    def in_basket(desc):
        cur = next((o for o in robot.objects() if o.description == desc), None)
        if cur is None:
            return True
        b = next(o for o in robot.objects() if o.category == "basket")
        return (abs(cur.pos[0] - b.pos[0]) <= b.size[0] / 2 and
                abs(cur.pos[1] - b.pos[1]) <= b.size[1] / 2)

    # Tall items first, flat items last, so nothing tall lands on a flat item.
    items.sort(key=lambda o: (-height(o), math.hypot(o.pos[0] - gx, o.pos[1] - gy)))
    for o in items:
        for _ in range(3):
            target = next((c for c in robot.objects() if c.description == o.description), o)
            try:
                robot.grasp(target)
                robot.place_on(basket)
            except PrimitiveError:
                continue
            if in_basket(o.description):
                break
