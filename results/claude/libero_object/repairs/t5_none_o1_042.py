def program(robot):
    fridge_words = ["cream cheese", "butter", "milk", "juice", "yogurt", "cheese",
                    "egg", "meat", "fish", "lettuce", "carrot", "tomato", "fruit",
                    "apple", "orange", "drink", "soda",
                    "ketchup", "bbq", "barbecue", "mayo", "mustard", "dressing"]
    condiment_words = ["ketchup", "bbq", "barbecue", "mayo", "mustard", "dressing"]
    pantry_words = ["sauce", "soup"]

    def is_fridge(o):
        d = (o.description + " " + o.category).lower()
        if o.category in ("basket", "can", "bowl", "plate", "mug"):
            return False
        if any(w in d for w in condiment_words):
            return True
        if any(w in d for w in pantry_words):
            return False
        if "pudding" in d and ("box" in d or "mix" in d):
            return False
        return any(w in d for w in fridge_words)

    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    targets = [o for o in objs if o is not basket and is_fridge(o)]
    gx, gy, _ = robot.gripper_pos()
    targets.sort(key=lambda o: math.hypot(o.pos[0] - gx, o.pos[1] - gy))

    for o in targets:
        for _ in range(3):
            try:
                robot.grasp(o)
                robot.place_on(basket)
                break
            except PrimitiveError:
                continue
