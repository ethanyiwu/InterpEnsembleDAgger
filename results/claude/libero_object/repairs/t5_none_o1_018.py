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

    def fresh(desc):
        return next((o for o in robot.objects() if o.description == desc), None)

    def in_basket(desc):
        o, b = fresh(desc), next(o for o in robot.objects() if o.category == "basket")
        if o is None:
            return False
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2 and
                o.pos[2] > b.pos[2] - b.size[2] / 2)

    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    targets = [o.description for o in objs if o is not basket and is_fridge(o)]
    gx, gy, _ = robot.gripper_pos()
    pos = {o.description: o.pos for o in objs}
    targets.sort(key=lambda d: math.hypot(pos[d][0] - gx, pos[d][1] - gy))

    for _ in range(3):
        pending = [d for d in targets if not in_basket(d)]
        if not pending:
            break
        for d in pending:
            for _ in range(3):
                try:
                    o = fresh(d)
                    b = next(x for x in robot.objects() if x.category == "basket")
                    robot.grasp(o)
                    robot.place_on(b)
                    if in_basket(d):
                        break
                except PrimitiveError:
                    continue
