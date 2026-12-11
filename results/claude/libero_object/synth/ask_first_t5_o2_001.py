def program(robot):
    keys = ("milk", "cheese", "butter", "yogurt", "cream", "juice", "egg", "dairy",
            "ketchup", "dressing", "sauce", "mayo", "mustard")
    basket = next(o for o in robot.objects() if o.category == "basket")
    items = [o for o in robot.objects()
             if o.category not in ("basket", "can")
             and "can" not in o.description.lower().split()
             and "pudding" not in o.description.lower()
             and any(k in o.description.lower() for k in keys)]
    for o in items:
        for _ in range(3):
            try:
                robot.grasp(o)
                robot.place_on(basket)
                break
            except PrimitiveError:
                pass
