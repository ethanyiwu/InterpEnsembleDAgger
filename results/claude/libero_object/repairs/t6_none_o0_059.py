def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant"]

    def scene():
        objs = robot.objects()
        basket = next(o for o in objs if o.category == "basket")
        items = [o for o in objs if o is not basket
                 and any(k in o.description.lower() for k in keywords)]
        return basket, items

    def in_basket(o, b):
        return (abs(o.pos[0] - b.pos[0]) <= b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) <= b.size[1] / 2 and
                o.pos[2] > b.pos[2] - b.size[2] / 2)

    for _ in range(4):
        basket, items = scene()
        todo = [o for o in items if not in_basket(o, basket)]
        if not todo:
            break
        gx, gy, _ = robot.gripper_pos()
        # Tall items first, flat items last, so flat items aren't buried/tipped out.
        todo.sort(key=lambda o: (-o.size[2], math.hypot(o.pos[0] - gx, o.pos[1] - gy)))
        for o in todo:
            for _ in range(3):
                try:
                    robot.grasp(o)
                    robot.place_on(basket)
                except PrimitiveError:
                    continue
                basket, cur = scene()
                o2 = next((c for c in cur if c.description == o.description), None)
                if o2 is None or in_basket(o2, basket):
                    break
                o = o2
