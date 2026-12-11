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
        if any(w in d for w in pantry_words):
            return False
        if "pudding" in d and ("box" in d or "mix" in d):
            return False
        return any(w in d for w in fridge_words)

    def in_basket(desc):
        objs = robot.objects()
        b = next(o for o in objs if o.category == "basket")
        o = next((o for o in objs if o.description == desc), None)
        if o is None:
            return False
        return (abs(o.pos[0] - b.pos[0]) <= b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) <= b.size[1] / 2)

    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    targets = [o for o in objs if o is not basket and is_fridge(o)]
    gx, gy, _ = robot.gripper_pos()
    targets.sort(key=lambda o: math.hypot(o.pos[0] - gx, o.pos[1] - gy))

    for t in targets:
        for _ in range(3):
            cur = next((o for o in robot.objects() if o.description == t.description), t)
            bsk = next(o for o in robot.objects() if o.category == "basket")
            try:
                robot.grasp(cur)
                robot.place_on(bsk)
            except PrimitiveError:
                continue
            if in_basket(t.description):
                break
