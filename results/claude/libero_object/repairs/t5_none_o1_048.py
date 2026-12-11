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

    def find(desc):
        for o in robot.objects():
            if o.description == desc:
                return o
        return None

    def in_basket(desc):
        o = find(desc)
        b = next((x for x in robot.objects() if x.category == "basket"), None)
        if o is None or b is None:
            return False
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2 and
                o.pos[2] > b.pos[2] - b.size[2] / 2 - 0.01)

    objs = robot.objects()
    targets = [o for o in objs if o.category != "basket" and is_fridge(o)]
    gx, gy, _ = robot.gripper_pos()
    # place tall items first so short ones don't get knocked or buried
    targets.sort(key=lambda o: (-o.size[2], math.hypot(o.pos[0] - gx, o.pos[1] - gy)))

    for t in targets:
        desc = t.description
        for _ in range(4):
            if in_basket(desc):
                break
            o = find(desc)
            basket = next(x for x in robot.objects() if x.category == "basket")
            if o is None:
                break
            try:
                robot.grasp(o)
                robot.place_on(basket)
            except PrimitiveError:
                continue
