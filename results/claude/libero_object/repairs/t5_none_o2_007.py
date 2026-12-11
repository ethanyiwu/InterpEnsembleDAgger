def program(robot):
    fridge_words = ["cream cheese", "butter", "milk", "juice", "yogurt", "cheese",
                    "egg", "ketchup", "salad dressing", "dressing",
                    "mayo", "mustard", "meat", "fish", "lettuce", "carrot", "tomato",
                    "fruit", "apple", "orange", "drink", "soda"]
    pantry_words = ["pudding", "chocolate", "cereal", "cookie", "cracker", "soup", "mix",
                    "bbq", "barbecue"]

    def is_fridge(o):
        d = (o.description + " " + o.category).lower()
        if o.category in ("basket", "can", "bowl", "plate", "mug"):
            return False
        if "can" in d.split() or any(w in d for w in pantry_words):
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
