def program(robot):
    fridge_words = ["cream cheese", "butter", "milk", "juice", "yogurt", "cheese",
                    "egg", "ketchup", "salad dressing", "bbq sauce", "barbecue sauce",
                    "mayo", "mustard", "meat", "fish", "lettuce", "carrot",
                    "tomato", "fruit", "apple", "orange", "drink", "soda"]

    def is_fridge(o):
        d = (o.description + " " + o.category).lower()
        if o.category in ("basket", "can", "bowl", "plate", "mug"):
            return False
        if "sauce can" in d or "soup" in d or "pudding" in d:
            return False
        return any(w in d for w in fridge_words)

    def find(desc):
        for o in robot.objects():
            if o.description == desc:
                return o
        return None

    def in_basket(desc):
        b = next(o for o in robot.objects() if o.category == "basket")
        o = find(desc)
        if o is None:
            return False
        return (abs(o.pos[0] - b.pos[0]) <= b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) <= b.size[1] / 2)

    objs = robot.objects()
    targets = [o for o in objs if o.category != "basket" and is_fridge(o)]
    gx, gy, _ = robot.gripper_pos()
    # small/flat items first so tall bottles don't block or knock them out
    targets.sort(key=lambda o: (o.size[2], math.hypot(o.pos[0] - gx, o.pos[1] - gy)))

    for t in targets:
        desc = t.description
        for _ in range(4):
            if in_basket(desc):
                break
            o = find(desc)
            basket = next(b for b in robot.objects() if b.category == "basket")
            if o is None:
                break
            try:
                robot.grasp(o)
                robot.place_on(basket)
            except PrimitiveError:
                continue

    # final pass: re-insert anything that ended up outside the basket
    for t in targets:
        for _ in range(3):
            if in_basket(t.description):
                break
            o = find(t.description)
            basket = next(b for b in robot.objects() if b.category == "basket")
            if o is None:
                break
            try:
                robot.grasp(o)
                robot.place_on(basket)
            except PrimitiveError:
                continue
