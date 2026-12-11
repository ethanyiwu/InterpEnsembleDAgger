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
        return (abs(c.pos[0] - b.pos[0]) <= b.size[0] / 2 + 0.01
                and abs(c.pos[1] - b.pos[1]) <= b.size[1] / 2 + 0.01
                and c.pos[2] > b.pos[2] - b.size[2] / 2 - 0.01)

    # tall items first so flat boxes can rest beside/on them without falling out
    gx, gy, _ = robot.gripper_pos()
    items.sort(key=lambda o: (-o.size[2], math.hypot(o.pos[0] - gx, o.pos[1] - gy)))
    for _ in range(3):
        for o in items:
            if in_basket(o):
                continue
            for _ in range(3):
                try:
                    robot.grasp(current(o))
                    robot.place_on(current(basket))
                except PrimitiveError:
                    continue
                if in_basket(o):
                    break
        if all(in_basket(o) for o in items):
            break
