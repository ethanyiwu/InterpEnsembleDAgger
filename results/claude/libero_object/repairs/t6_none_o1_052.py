def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant"]
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    items = [o for o in objs if o is not basket
             and any(k in o.description.lower() for k in keywords)]
    gx, gy, _ = robot.gripper_pos()
    # Tall items first so flat items don't raise the floor and make tall ones topple out.
    items.sort(key=lambda o: (-o.size[2], math.hypot(o.pos[0] - gx, o.pos[1] - gy)))

    def in_basket(desc):
        cur = robot.objects()
        b = next(o for o in cur if o.category == "basket")
        o = next((o for o in cur if o.description == desc), None)
        if o is None:
            return False
        return (abs(o.pos[0] - b.pos[0]) <= b.size[0] / 2
                and abs(o.pos[1] - b.pos[1]) <= b.size[1] / 2
                and o.pos[2] <= b.pos[2] + b.size[2] / 2 + 0.05)

    for o in items:
        for _ in range(3):
            cur = next((c for c in robot.objects() if c.description == o.description), o)
            b = next(c for c in robot.objects() if c.category == "basket")
            try:
                robot.grasp(cur)
                robot.place_on(b)
            except PrimitiveError:
                continue
            if in_basket(o.description):
                break
