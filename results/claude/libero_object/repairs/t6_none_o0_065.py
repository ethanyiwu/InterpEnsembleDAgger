def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant"]
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    items = [o for o in objs if o is not basket
             and any(k in o.description.lower() for k in keywords)]
    gx, gy, _ = robot.gripper_pos()
    # Tall items must go in first; flat items placed first make tall ones stick out.
    items.sort(key=lambda o: (-max(o.size), math.hypot(o.pos[0] - gx, o.pos[1] - gy)))

    def current(o):
        return next((c for c in robot.objects() if c.description == o.description), o)

    def in_basket(o):
        b = current(basket)
        c = current(o)
        return (abs(c.pos[0] - b.pos[0]) <= b.size[0] / 2 + 0.02 and
                abs(c.pos[1] - b.pos[1]) <= b.size[1] / 2 + 0.02 and
                c.pos[2] > b.pos[2] - b.size[2] / 2)

    for o in items:
        for _ in range(3):
            try:
                robot.grasp(current(o))
                robot.place_on(current(basket))
            except PrimitiveError:
                continue
            if in_basket(o):
                break
