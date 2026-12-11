def program(robot):
    fridge_words = ["cream cheese", "butter", "milk", "juice", "yogurt", "cheese",
                    "egg", "ketchup", "salad dressing", "meat", "fish", "lettuce",
                    "carrot", "tomato", "fruit", "apple", "orange", "soda"]

    def is_fridge(o):
        d = (o.description + " " + o.category).lower()
        if o.category in ("basket", "can", "bowl", "plate", "mug"):
            return False
        if "soup" in d or "bbq" in d or "pudding" in d:
            return False
        return any(w in d for w in fridge_words)

    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    remaining = [o for o in objs if o is not basket and is_fridge(o)]

    while remaining:
        gx, gy, _ = robot.gripper_pos()
        o = min(remaining, key=lambda t: math.hypot(t.pos[0] - gx, t.pos[1] - gy))
        remaining.remove(o)
        for _ in range(3):
            try:
                robot.grasp(o)
                robot.place_on(basket)
                break
            except PrimitiveError:
                continue
