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

    def fresh(o):
        for p in robot.objects():
            if p.description == o.description and p.category == o.category:
                return p
        return o

    def in_basket(o, b):
        o, b = fresh(o), fresh(b)
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2 and
                o.pos[2] < b.pos[2] + b.size[2] / 2 + 0.02)

    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    targets = [o for o in objs if o is not basket and is_fridge(o)]
    # tall items first so short ones don't end up stacked on top of them sticking out
    targets.sort(key=lambda o: -o.size[2])

    for _ in range(3):
        for o in targets:
            if in_basket(o, basket):
                continue
            for _ in range(3):
                try:
                    robot.grasp(fresh(o))
                    robot.place_on(fresh(basket))
                except PrimitiveError:
                    continue
                if in_basket(o, basket):
                    break
        if all(in_basket(o, basket) for o in targets):
            break
