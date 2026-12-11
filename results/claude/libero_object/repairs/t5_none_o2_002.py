def program(robot):
    fridge_words = ["cream cheese", "butter", "milk", "juice", "yogurt", "cheese",
                    "egg", "ketchup", "salad dressing", "dressing", "pudding", "sauce",
                    "mayo", "mustard", "meat", "fish", "lettuce", "carrot", "tomato",
                    "fruit", "apple", "orange", "drink", "soda"]

    def is_fridge(o):
        d = (o.description + " " + o.category).lower()
        if o.category in ("basket", "can", "bowl", "plate", "mug"):
            return False
        if "can" in d.split() or "soup" in d:
            return False
        return any(w in d for w in fridge_words)

    def in_basket(o, b):
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2)

    for _ in range(4):
        objs = robot.objects()
        basket = next(o for o in objs if o.category == "basket")
        targets = [o for o in objs if o is not basket and is_fridge(o)
                   and not in_basket(o, basket)]
        if not targets:
            break
        gx, gy, _ = robot.gripper_pos()
        # tall items first, then nearest
        targets.sort(key=lambda o: (-o.size[2], math.hypot(o.pos[0] - gx, o.pos[1] - gy)))
        for o in targets:
            for _ in range(3):
                try:
                    robot.grasp(o)
                    robot.place_on(basket)
                    break
                except PrimitiveError:
                    continue
