def program(robot):
    perishable = ("milk", "butter", "cream", "cheese", "yogurt", "juice", "egg",
                  "ketchup", "dressing", "pudding", "meat", "fish", "lettuce",
                  "carrot", "fruit", "apple", "orange", "soda", "drink")
    shelf_stable = ("can", "soup", "cereal", "bread", "pasta", "rice", "cookie",
                    "chips", "cracker", "bowl", "plate", "mug", "basket")

    def goes_in_fridge(o):
        words = set(o.description.lower().replace("_", " ").split())
        words |= set(o.category.lower().replace("_", " ").split())
        if words & set(shelf_stable):
            return False
        return any(p in w for w in words for p in perishable)

    objs = robot.objects()
    basket = max((o for o in objs if o.category == "basket"),
                 key=lambda o: o.size[0] * o.size[1])
    bx, by = basket.pos[0], basket.pos[1]
    items = [o for o in objs if o is not basket and goes_in_fridge(o)]
    items.sort(key=lambda o: -math.hypot(o.pos[0] - bx, o.pos[1] - by))

    for o in items:
        for _ in range(3):
            try:
                robot.grasp(o)
                robot.place_on(basket)
                break
            except PrimitiveError:
                pass
