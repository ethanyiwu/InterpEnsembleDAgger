def program(robot):
    perishable = ("milk", "butter", "cheese", "cream", "yogurt", "juice", "egg",
                  "ketchup", "dressing", "pudding", "meat", "fish", "lettuce",
                  "fruit", "apple", "soda", "drink")
    shelf_stable = ("can", "soup", "cereal", "bread", "pasta", "rice", "cookie",
                    "chips", "cracker", "bbq")

    def needs_fridge(o):
        words = o.description.lower().split() + [o.category.lower()]
        text = " ".join(words)
        if any(w in shelf_stable for w in words) or "bbq" in text:
            return False
        return any(p in text for p in perishable)

    objs = robot.objects()
    basket = max((o for o in objs if o.category == "basket"),
                 key=lambda o: o.size[0] * o.size[1] * o.size[2])
    bx, by, _ = basket.pos
    items = [o for o in objs if o is not basket and needs_fridge(o)]
    items.sort(key=lambda o: -math.hypot(o.pos[0] - bx, o.pos[1] - by))

    for o in items:
        for _ in range(3):
            try:
                robot.grasp(o)
                robot.place_on(basket)
                break
            except PrimitiveError:
                pass
