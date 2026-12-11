def program(robot):
    fridge_words = ["cream cheese", "butter", "milk", "juice", "yogurt", "cheese",
                    "egg", "ketchup", "salad dressing", "dressing", "sauce",
                    "mayo", "mustard", "meat", "fish", "lettuce", "carrot", "tomato",
                    "fruit", "apple", "orange", "drink", "soda"]
    pantry_words = ["pudding", "chocolate", "cereal", "cookie", "cracker", "soup", "mix"]

    def is_fridge(o):
        d = (o.description + " " + o.category).lower()
        if o.category in ("basket", "can", "bowl", "plate", "mug"):
            return False
        if "can" in d.split() or any(w in d for w in pantry_words):
            return False
        return any(w in d for w in fridge_words)

    def find(desc):
        return next((o for o in robot.objects() if o.description == desc), None)

    def in_basket(o, b):
        return (abs(o.pos[0] - b.pos[0]) <= b.size[0] / 2 + 0.01 and
                abs(o.pos[1] - b.pos[1]) <= b.size[1] / 2 + 0.01)

    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    targets = [o for o in objs if o is not basket and is_fridge(o)]
    # Flat items first so tall bottles don't block or knock them out.
    targets.sort(key=lambda o: o.size[2])

    for t in targets:
        desc = t.description
        for _ in range(4):
            o = find(desc)
            b = next((x for x in robot.objects() if x.category == "basket"), basket)
            if o is None or in_basket(o, b):
                break
            try:
                robot.grasp(o)
                robot.place_on(b)
            except PrimitiveError:
                continue

    # Final pass: re-place anything that fell out of the basket.
    for _ in range(2):
        b = next((x for x in robot.objects() if x.category == "basket"), basket)
        for t in targets:
            o = find(t.description)
            if o is not None and not in_basket(o, b):
                try:
                    robot.grasp(o)
                    robot.place_on(b)
                except PrimitiveError:
                    pass
