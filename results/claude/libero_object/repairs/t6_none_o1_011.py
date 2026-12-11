def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant"]
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    items = [o for o in objs if o is not basket
             and any(k in o.description.lower() for k in keywords)]

    def current(o):
        for c in robot.objects():
            if c.description == o.description and c.category == o.category:
                return c
        return o

    def in_basket(o):
        b = current(basket)
        c = current(o)
        return (abs(c.pos[0] - b.pos[0]) < b.size[0] / 2
                and abs(c.pos[1] - b.pos[1]) < b.size[1] / 2
                and c.pos[2] < b.pos[2] + b.size[2] / 2 + 0.03)

    # Tall items first so flat items don't get buried/displaced under them
    gx, gy, _ = robot.gripper_pos()
    items.sort(key=lambda o: (-o.size[2], math.hypot(o.pos[0] - gx, o.pos[1] - gy)))
    for o in items:
        for _ in range(4):
            if in_basket(o):
                break
            try:
                robot.grasp(current(o))
                robot.place_on(current(basket))
            except PrimitiveError:
                continue
    # Final pass: re-place anything knocked out by later placements
    for o in items:
        for _ in range(3):
            if in_basket(o):
                break
            try:
                robot.grasp(current(o))
                robot.place_on(current(basket))
            except PrimitiveError:
                continue
