def program(robot):
    keywords = ("milk", "cream cheese", "butter", "salad dressing", "yogurt", "cheese", "cream")
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    targets = [o for o in objs if o is not basket and
               (any(k in o.description.lower() for k in keywords) or o.category in ("cream_cheese", "carton"))]
    for o in targets:
        for _ in range(3):
            try:
                robot.grasp(o)
                break
            except PrimitiveError:
                continue
        else:
            continue
        robot.place_on(basket)
