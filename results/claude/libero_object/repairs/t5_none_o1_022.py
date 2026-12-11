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
        return next((o for o in robot.objects() if o.description == desc), None)

    def in_basket(o, b):
        return (abs(o.pos[0] - b.pos[0]) < b.size[0] / 2 and
                abs(o.pos[1] - b.pos[1]) < b.size[1] / 2 and
                o.pos[2] < b.pos[2] + b.size[2] / 2 + 0.03)

    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    targets = [o for o in objs if o is not basket and is_fridge(o)]
    gx, gy, _ = robot.gripper_pos()
    targets.sort(key=lambda o: math.hypot(o.pos[0] - gx, o.pos[1] - gy))

    bx, by = basket.pos[0], basket.pos[1]
    ox, oy = basket.size[0] / 4, basket.size[1] / 4
    spots = [None, (bx + ox, by + oy), (bx - ox, by - oy),
             (bx + ox, by - oy), (bx - ox, by + oy), (bx, by)]

    for t in targets:
        for spot in spots:
            o = find(t.description)
            b = next(x for x in robot.objects() if x.category == "basket")
            if o is None or in_basket(o, b):
                break
            try:
                robot.grasp(o)
                if spot is None:
                    robot.place_on(b)
                else:
                    robot.place_at(spot[0], spot[1])
            except PrimitiveError:
                continue
