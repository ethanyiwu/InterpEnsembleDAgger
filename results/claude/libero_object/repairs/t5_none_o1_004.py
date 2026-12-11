def program(robot):
    fridge_words = ["cream cheese", "butter", "milk", "juice", "yogurt", "cheese",
                    "egg", "ketchup", "salad dressing", "dressing", "pudding",
                    "bbq sauce", "barbecue sauce", "mayo", "mustard",
                    "meat", "fish", "lettuce", "carrot", "tomato", "fruit", "apple",
                    "orange", "drink", "soda"]

    def is_fridge(o):
        d = (o.description + " " + o.category).lower()
        if o.category in ("basket", "can", "bowl", "plate", "mug"):
            return False
        if "sauce can" in d or "soup" in d:
            return False
        return any(w in d for w in fridge_words)

    def in_basket(o, b):
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 + 0.02 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2 + 0.02)

    def find(desc):
        return next((o for o in robot.objects() if o.description == desc), None)

    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    targets = [o for o in objs if o is not basket and is_fridge(o)]
    gx, gy, _ = robot.gripper_pos()
    targets.sort(key=lambda o: math.hypot(o.pos[0] - gx, o.pos[1] - gy))

    for o in targets:
        for _ in range(3):
            cur = find(o.description) or o
            if in_basket(cur, basket):
                break
            try:
                robot.grasp(cur)
                robot.place_on(basket)
            except PrimitiveError:
                continue
