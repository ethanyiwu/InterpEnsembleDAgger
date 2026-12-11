def program(robot):
    keywords = ["juice", "pudding", "chocolate", "cookie", "cookies", "candy",
                "sweet", "cereal", "muffin", "donut", "pastry", "jam", "syrup",
                "milk", "yogurt", "granola", "waffle", "pancake", "cake", "snack"]
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    items = [o for o in objs if o is not basket and
             any(k in o.description.lower() for k in keywords)]
    for o in items:
        for _ in range(3):
            try:
                robot.grasp(o)
                robot.place_on(basket)
                break
            except PrimitiveError:
                continue
