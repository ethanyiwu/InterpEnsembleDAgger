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

    def current(o):
        return next((x for x in robot.objects() if x.description == o.description), o)

    def in_basket(o):
        objs = robot.objects()
        b = next(x for x in objs if x.category == "basket")
        c = next((x for x in objs if x.description == o.description), None)
        if c is None:
            return False
        return (abs(c.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(c.pos[1] - b.pos[1]) < b.size[1] / 2)

    objs = robot.objects()
    targets = [o for o in objs if o.category != "basket" and is_fridge(o)]
    gx, gy, _ = robot.gripper_pos()
    targets.sort(key=lambda o: math.hypot(o.pos[0] - gx, o.pos[1] - gy))

    for _ in range(2):
        for o in targets:
            for _ in range(4):
                if in_basket(o):
                    break
                try:
                    robot.grasp(current(o))
                    basket = next(x for x in robot.objects() if x.category == "basket")
                    robot.place_on(basket)
                except PrimitiveError:
                    continue
