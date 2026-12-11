def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant"]

    def find(desc):
        return next((o for o in robot.objects() if o.description == desc), None)

    def in_basket(o, b):
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2 and
                o.pos[2] > b.pos[2] - b.size[2] / 2 + 0.005)

    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    descs = [o.description for o in objs if o.category != "basket"
             and any(k in o.description.lower() for k in keywords)]
    gx, gy, _ = robot.gripper_pos()
    # Put larger items in first so small items are not buried or knocked out.
    descs.sort(key=lambda d: (-find(d).size[2],
                              math.hypot(find(d).pos[0] - gx, find(d).pos[1] - gy)))
    for d in descs:
        for _ in range(4):
            o = find(d)
            basket = next(b for b in robot.objects() if b.category == "basket")
            if o is None or in_basket(o, basket):
                break
            try:
                robot.grasp(o)
                robot.place_on(basket)
            except PrimitiveError:
                continue
    # Final pass: re-place anything that ended up outside the basket.
    for d in descs:
        for _ in range(3):
            o = find(d)
            basket = next(b for b in robot.objects() if b.category == "basket")
            if o is None or in_basket(o, basket):
                break
            try:
                robot.grasp(o)
                robot.place_on(basket)
            except PrimitiveError:
                continue
