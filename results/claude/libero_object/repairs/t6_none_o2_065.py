def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant"]
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    items = [o for o in objs if o is not basket
             and any(k in o.description.lower() for k in keywords)]
    gx, gy, _ = robot.gripper_pos()
    # Tall items first so they stand on the basket floor; flat items go on top/in gaps.
    items.sort(key=lambda o: (-o.size[2], math.hypot(o.pos[0] - gx, o.pos[1] - gy)))

    def in_basket(o):
        cur = next((p for p in robot.objects() if p.description == o.description), None)
        if cur is None:
            return False
        bx, by, _ = basket.pos
        return (abs(cur.pos[0] - bx) <= basket.size[0] / 2 and
                abs(cur.pos[1] - by) <= basket.size[1] / 2)

    for o in items:
        for _ in range(3):
            try:
                robot.grasp(o)
                robot.place_on(basket)
            except PrimitiveError:
                continue
            if in_basket(o):
                break
