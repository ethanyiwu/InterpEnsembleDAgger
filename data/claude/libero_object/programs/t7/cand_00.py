def program(robot):
    keywords = ["juice", "milk", "cereal", "butter", "cream cheese", "yogurt", "coffee",
                "tea", "bread", "toast", "bagel", "jam", "jelly", "honey", "egg", "oat",
                "granola", "pancake", "waffle", "syrup", "muffin", "croissant", "bacon"]
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    items = [o for o in objs if o.category != "basket"
             and any(k in o.description.lower() for k in keywords)]
    for o in items:
        for _ in range(3):
            try:
                robot.grasp(o)
                robot.place_on(basket)
                break
            except PrimitiveError:
                continue
