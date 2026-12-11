def program(robot):
    fridge_words = ["cream cheese", "butter", "milk", "juice", "yogurt", "cheese",
                    "egg", "meat", "fish", "lettuce", "carrot", "tomato", "fruit",
                    "apple", "orange", "drink", "soda"]
    pantry_words = ["ketchup", "bbq", "barbecue", "mayo", "mustard",
                    "sauce", "soup", "dressing"]

    def is_fridge(o):
        d = (o.description + " " + o.category).lower()
        if o.category in ("basket", "can", "bowl", "plate", "mug"):
            return False
        if any(w in d for w in pantry_words):
            return False
        if "pudding" in d and ("box" in d or "mix" in d):
            return False
        return any(w in d for w in fridge_words)

    def current(o):
        for c in robot.objects():
            if c.description == o.description:
                return c
        return o

    def in_basket(o, b):
        c = current(o)
        return (abs(c.pos[0] - b.pos[0]) <= b.size[0] / 2 and
                abs(c.pos[1] - b.pos[1]) <= b.size[1] / 2 and
                c.pos[2] - c.size[2] / 2 <= b.pos[2] + b.size[2] / 2)

    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    targets = [o for o in objs if o is not basket and is_fridge(o)]
    gx, gy, _ = robot.gripper_pos()
    # Tall items first so flat items don't end up underneath and prop them up.
    targets.sort(key=lambda o: (-o.size[2], math.hypot(o.pos[0] - gx, o.pos[1] - gy)))

    for o in targets:
        for _ in range(3):
            try:
                robot.grasp(current(o))
                robot.place_on(current(basket))
            except PrimitiveError:
                continue
            if in_basket(o, current(basket)):
                break
