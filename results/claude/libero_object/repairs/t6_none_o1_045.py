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
            if c.description == o.description:
                return c
        return o

    def in_basket(o):
        b = next(c for c in robot.objects() if c.category == "basket")
        p = current(o).pos
        return (abs(p[0] - b.pos[0]) <= b.size[0] / 2 + 0.01 and
                abs(p[1] - b.pos[1]) <= b.size[1] / 2 + 0.01 and
                p[2] <= b.pos[2] + b.size[2] / 2 + 0.05)

    # Tall items first so flat boxes end up on top and don't get knocked out.
    gx, gy, _ = robot.gripper_pos()
    items.sort(key=lambda o: (-o.size[2], math.hypot(o.pos[0] - gx, o.pos[1] - gy)))

    for _ in range(3):
        for o in items:
            for _ in range(3):
                if in_basket(o):
                    break
                try:
                    robot.grasp(current(o))
                    robot.place_on(basket)
                except PrimitiveError:
                    continue
        if all(in_basket(o) for o in items):
            break
