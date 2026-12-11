def program(robot):
    fridge_words = ["cream cheese", "butter", "milk", "juice", "yogurt", "cheese",
                    "egg", "meat", "fish", "lettuce", "carrot", "tomato", "fruit",
                    "apple", "orange", "drink", "soda",
                    "salad dressing", "dressing", "mayo"]
    pantry_words = ["sauce", "ketchup", "mustard", "soup", "pudding"]

    def is_fridge(o):
        d = (o.description + " " + o.category).lower()
        if o.category in ("basket", "can", "bowl", "plate", "mug"):
            return False
        if any(w in d for w in ("dressing", "mayo", "salad dressing")):
            return True
        if any(w in d for w in pantry_words):
            return False
        return any(w in d for w in fridge_words)

    def current(desc, cat):
        return next((p for p in robot.objects()
                     if p.description == desc and p.category == cat), None)

    def in_basket(o):
        b = current(basket.description, "basket") or basket
        c = current(o.description, o.category)
        if c is None:
            return False
        return (abs(c.pos[0] - b.pos[0]) <= b.size[0] / 2 and
                abs(c.pos[1] - b.pos[1]) <= b.size[1] / 2 and
                c.pos[2] - c.size[2] / 2 < b.pos[2] + b.size[2] / 2)

    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    targets = [o for o in objs if o is not basket and is_fridge(o)]
    gx, gy, _ = robot.gripper_pos()
    targets.sort(key=lambda o: math.hypot(o.pos[0] - gx, o.pos[1] - gy))

    for o in targets:
        for _ in range(4):
            if in_basket(o):
                break
            obj = current(o.description, o.category) or o
            try:
                robot.grasp(obj)
                robot.place_on(current(basket.description, "basket") or basket)
            except PrimitiveError:
                continue
        # re-check earlier items in case a later placement knocked them out
    for o in targets:
        for _ in range(3):
            if in_basket(o):
                break
            try:
                robot.grasp(current(o.description, o.category) or o)
                robot.place_on(current(basket.description, "basket") or basket)
            except PrimitiveError:
                continue
