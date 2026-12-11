def program(robot):
    perishable = ("milk", "butter", "cheese", "cream", "juice", "yogurt", "yoghurt",
                  "egg", "ketchup", "dressing", "pudding", "meat", "fish", "chicken",
                  "lettuce", "fruit", "apple", "carrot", "wine", "beer", "soda")
    shelf_stable = ("can", "soup", "sauce", "cereal", "bread", "pasta", "rice",
                    "cookie", "chips", "cracker", "bowl", "plate", "mug", "basket")

    def belongs_in_fridge(o):
        words = set((o.description + " " + o.category).lower().replace("_", " ").split())
        if words & set(shelf_stable):
            return False
        return any(w.startswith(p) for w in words for p in perishable)

    objs = robot.objects()
    basket = max((o for o in objs if o.category == "basket"),
                 key=lambda o: o.size[0] * o.size[1] * o.size[2])
    bx, by, _ = basket.pos
    items = [o for o in objs if o is not basket and belongs_in_fridge(o)]
    items.sort(key=lambda o: -math.hypot(o.pos[0] - bx, o.pos[1] - by))

    for o in items:
        for _ in range(3):
            try:
                robot.grasp(o)
                robot.place_on(basket)
                break
            except Exception:
                continue
