def program(robot):
    perishable = ("milk", "butter", "cheese", "yogurt", "cream", "juice", "egg",
                  "ketchup", "dressing", "pudding", "meat", "fish", "lettuce")
    shelf_stable = ("soup", "sauce can", "cereal", "bread", "pasta", "rice",
                    "cookie", "chips", "cracker", "bbq")
    containers = {"basket", "bowl", "plate", "mug", "can", "tray"}

    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")

    def goes_in_fridge(o):
        if o.category in containers:
            return False
        text = f"{o.category.replace('_', ' ')} {o.description}".lower()
        if any(k in text for k in shelf_stable):
            return False
        return any(k in text for k in perishable)

    bx, by, _ = basket.pos
    items = sorted((o for o in objs if goes_in_fridge(o)),
                   key=lambda o: -math.hypot(o.pos[0] - bx, o.pos[1] - by))

    for o in items:
        for _ in range(3):
            try:
                robot.grasp(o)
                robot.place_on(basket)
                break
            except PrimitiveError:
                pass
