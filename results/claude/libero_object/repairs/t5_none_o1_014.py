def program(robot):
    fridge_words = ["cream cheese", "butter", "milk", "juice", "yogurt", "cheese",
                    "egg", "meat", "fish", "lettuce", "carrot", "tomato", "fruit",
                    "apple", "orange", "drink", "soda", "dressing", "ketchup",
                    "bbq", "barbecue", "mayo", "mustard", "sauce", "salsa", "jam"]
    pantry_words = ["soup", "cereal", "pasta", "rice", "flour", "sugar", "chips",
                    "cookie", "cracker"]

    def is_fridge(o):
        d = (o.description + " " + o.category).lower()
        if o.category in ("basket", "can", "bowl", "plate", "mug"):
            return False
        if any(w in d for w in pantry_words):
            return False
        if "pudding" in d and ("box" in d or "mix" in d):
            return False
        return any(w in d for w in fridge_words)

    def in_basket(desc, basket):
        for o in robot.objects():
            if o.description == desc:
                return (abs(o.pos[0] - basket.pos[0]) < basket.size[0] / 2 and
                        abs(o.pos[1] - basket.pos[1]) < basket.size[1] / 2)
        return False

    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    targets = [o for o in objs if o is not basket and is_fridge(o)]
    gx, gy, _ = robot.gripper_pos()
    targets.sort(key=lambda o: math.hypot(o.pos[0] - gx, o.pos[1] - gy))

    for t in targets:
        for _ in range(3):
            o = next((x for x in robot.objects() if x.description == t.description), t)
            try:
                robot.grasp(o)
                robot.place_on(basket)
            except PrimitiveError:
                continue
            if in_basket(t.description, basket):
                break
