def program(robot):
    fridge_words = ["cream cheese", "butter", "milk", "juice", "yogurt", "cheese",
                    "egg", "meat", "fish", "lettuce", "carrot", "tomato", "fruit",
                    "apple", "orange", "drink", "soda", "dressing"]
    pantry_words = ["ketchup", "bbq", "barbecue", "mayo", "mustard",
                    "sauce", "soup"]

    def is_fridge(o):
        d = (o.description + " " + o.category).lower()
        if o.category in ("basket", "can", "bowl", "plate", "mug"):
            return False
        if "dressing" in d:
            return True
        if any(w in d for w in pantry_words):
            return False
        if "pudding" in d and ("box" in d or "mix" in d):
            return False
        return any(w in d for w in fridge_words)

    def current(desc):
        for o in robot.objects():
            if o.description == desc:
                return o
        return None

    def in_basket(desc):
        o = current(desc)
        b = next((x for x in robot.objects() if x.category == "basket"), None)
        if o is None or b is None:
            return False
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 + 0.01 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2 + 0.01 and
                o.pos[2] < b.pos[2] + b.size[2] / 2 + 0.05)

    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    targets = [o for o in objs if o is not basket and is_fridge(o)]
    # tall items first so flat items don't get knocked out or stacked on
    targets.sort(key=lambda o: -o.size[2])
    descs = [o.description for o in targets]

    for _ in range(4):
        pending = [d for d in descs if not in_basket(d)]
        if not pending:
            break
        for d in pending:
            for _ in range(3):
                o = current(d)
                b = next(x for x in robot.objects() if x.category == "basket")
                if o is None:
                    break
                try:
                    robot.grasp(o)
                    robot.place_on(b)
                except PrimitiveError:
                    continue
                if in_basket(d):
                    break
