def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant"]

    def is_item(o):
        return o.category != "basket" and any(k in o.description.lower() for k in keywords)

    def in_basket(o, b):
        return (abs(o.pos[0] - b.pos[0]) <= b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) <= b.size[1] / 2 and
                o.pos[2] > b.pos[2] - b.size[2] / 2)

    def height(o):
        return max(o.size[2], 2 * o.pos[2])

    for _ in range(3):
        objs = robot.objects()
        basket = next(o for o in objs if o.category == "basket")
        items = [o for o in objs if is_item(o) and not in_basket(o, basket)]
        if not items:
            break
        gx, gy, _ = robot.gripper_pos()
        # Tall items first, flat items last, so nothing lands on a flat item.
        items.sort(key=lambda o: (-height(o), math.hypot(o.pos[0] - gx, o.pos[1] - gy)))
        for o in items:
            for _ in range(3):
                try:
                    robot.grasp(o)
                    robot.place_on(basket)
                    break
                except PrimitiveError:
                    continue
