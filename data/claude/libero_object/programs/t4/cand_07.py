def program(robot):
    perishable = ("milk", "juice", "butter", "cheese", "yogurt", "egg", "ketchup",
                  "dressing", "pudding", "meat", "fish", "lettuce", "fruit")
    shelf_stable = ("can", "soup", "cereal", "bread", "pasta", "rice", "cookie",
                    "chips", "cracker", "bbq")

    def needs_fridge(o):
        text = f"{o.category} {o.description}".lower()
        if any(w in text for w in shelf_stable):
            return False
        return any(w in text for w in perishable)

    objs = robot.objects()
    basket = min((o for o in objs if o.category == "basket"),
                 key=lambda b: b.size[0] * b.size[1], default=None)
    if basket is None:
        return
    items = [o for o in objs if o is not basket and o.category not in
             ("basket", "bowl", "plate", "mug") and needs_fridge(o)]
    items.sort(key=lambda o: math.dist(o.pos[:2], basket.pos[:2]))

    for o in items:
        for _ in range(3):
            try:
                robot.grasp(o)
                robot.place_on(basket)
                break
            except PrimitiveError:
                pass
