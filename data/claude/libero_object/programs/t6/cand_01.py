def program(robot):
    keywords = ["juice", "milk", "cereal", "coffee", "tea", "butter", "cream cheese",
                "yogurt", "bread", "toast", "egg", "jam", "jelly", "honey", "syrup",
                "oat", "granola", "bagel", "muffin", "pancake", "waffle", "croissant"]
    objs = robot.objects()
    basket = next(o for o in objs if o.category == "basket")
    items = [o for o in objs if o.category != "basket"
             and any(k in o.description.lower() for k in keywords)]
    for obj in items:
        for _ in range(3):
            try:
                robot.grasp(obj)
                robot.place_on(basket)
                break
            except PrimitiveError:
                continue
