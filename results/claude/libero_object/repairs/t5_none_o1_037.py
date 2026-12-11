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
        return next((o for o in robot.objects() if o.description == desc), None)

    def in_basket(desc):
        o, b = current(desc), current(basket_desc)
        if o is None or b is None:
            return False
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 + 0.01 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2 + 0.01)

    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    basket_desc = basket.description
    targets = [o.description for o in objs if o is not basket and is_fridge(o)]

    for _ in range(4):
        todo = [d for d in targets if not in_basket(d)]
        if not todo:
            break
        gx, gy, _ = robot.gripper_pos()
        todo.sort(key=lambda d: math.hypot(current(d).pos[0] - gx, current(d).pos[1] - gy))
        for d in todo:
            for _ in range(3):
                try:
                    robot.grasp(current(d))
                    robot.place_on(current(basket_desc))
                    break
                except PrimitiveError:
                    continue
