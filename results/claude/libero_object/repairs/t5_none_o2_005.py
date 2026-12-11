def program(robot):
    fridge_words = ["cream cheese", "butter", "milk", "juice", "yogurt", "cheese",
                    "egg", "ketchup", "salad dressing", "dressing", "sauce",
                    "mayo", "mustard", "meat", "fish", "lettuce", "carrot", "tomato",
                    "fruit", "apple", "orange", "drink", "soda"]
    pantry_words = ["pudding", "chocolate", "cereal", "cookie", "cracker", "soup", "mix"]

    def is_fridge(o):
        d = (o.description + " " + o.category).lower()
        if o.category in ("basket", "can", "bowl", "plate", "mug"):
            return False
        if "can" in d.split() or any(w in d for w in pantry_words):
            return False
        return any(w in d for w in fridge_words)

    def fresh(o):
        for p in robot.objects():
            if p.description == o.description:
                return p
        return o

    def in_basket(o, b):
        o, b = fresh(o), fresh(b)
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 + 0.01 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2 + 0.01 and
                o.pos[2] > b.pos[2] - b.size[2] / 2)

    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    targets = [o for o in objs if o is not basket and is_fridge(o)]
    gx, gy, _ = robot.gripper_pos()
    targets.sort(key=lambda o: math.hypot(o.pos[0] - gx, o.pos[1] - gy))

    for _ in range(4):
        pending = [o for o in targets if not in_basket(o, basket)]
        if not pending:
            break
        for o in pending:
            for _ in range(3):
                try:
                    robot.grasp(fresh(o))
                    robot.place_on(fresh(basket))
                except PrimitiveError:
                    continue
                if in_basket(o, basket):
                    break
