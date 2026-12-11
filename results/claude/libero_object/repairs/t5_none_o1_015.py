def program(robot):
    fridge_words = ["cream cheese", "butter", "milk", "juice", "yogurt", "cheese",
                    "egg", "meat", "fish", "lettuce", "carrot", "tomato", "fruit",
                    "apple", "orange", "drink", "soda", "dressing", "ketchup",
                    "bbq", "barbecue", "mayo", "mustard"]
    pantry_words = ["tomato sauce", "soup", "cereal", "pasta", "cracker", "cookie"]

    def is_fridge(o):
        d = (o.description + " " + o.category).lower()
        if o.category in ("basket", "can", "bowl", "plate", "mug"):
            return False
        if any(w in d for w in pantry_words):
            return False
        if "pudding" in d and ("box" in d or "mix" in d):
            return False
        return any(w in d for w in fridge_words)

    def in_basket(o, b):
        cur = next((c for c in robot.objects() if c.description == o.description), None)
        if cur is None:
            return True
        return (abs(cur.pos[0] - b.pos[0]) <= b.size[0] / 2 + 0.01 and
                abs(cur.pos[1] - b.pos[1]) <= b.size[1] / 2 + 0.01)

    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    targets = [o for o in objs if o is not basket and is_fridge(o)]
    gx, gy, _ = robot.gripper_pos()
    targets.sort(key=lambda o: math.hypot(o.pos[0] - gx, o.pos[1] - gy))

    for o in targets:
        for _ in range(3):
            try:
                cur = next((c for c in robot.objects() if c.description == o.description), o)
                robot.grasp(cur)
                robot.place_on(basket)
                if in_basket(o, basket):
                    break
            except PrimitiveError:
                continue
