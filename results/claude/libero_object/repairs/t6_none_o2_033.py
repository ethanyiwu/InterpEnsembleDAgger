def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt",
                "coffee", "tea", "bread", "toast", "egg", "jam", "oat",
                "granola", "pancake", "waffle", "bagel", "muffin", "croissant"]
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    names = [o.description for o in objs if o is not basket
             and any(k in o.description.lower() for k in keywords)]

    def find(desc):
        return next((o for o in robot.objects() if o.description == desc), None)

    def in_basket(o):
        b = find(basket.description) or basket
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2
                and abs(o.pos[1] - b.pos[1]) < b.size[1] / 2
                and o.pos[2] > b.pos[2] - b.size[2] / 2)

    def dist(desc):
        o = find(desc)
        gx, gy, _ = robot.gripper_pos()
        return math.hypot(o.pos[0] - gx, o.pos[1] - gy)

    # place tall items first so flat ones don't get buried/knocked out
    names.sort(key=lambda d: (-find(d).size[2], dist(d)))
    for desc in names:
        for _ in range(4):
            o = find(desc)
            if o is None or in_basket(o):
                break
            try:
                robot.grasp(o)
                robot.place_on(find(basket.description) or basket)
            except PrimitiveError:
                continue
    # final pass: re-check everything and fix anything that fell out
    for desc in names:
        for _ in range(3):
            o = find(desc)
            if o is None or in_basket(o):
                break
            try:
                robot.grasp(o)
                robot.place_on(find(basket.description) or basket)
            except PrimitiveError:
                continue
