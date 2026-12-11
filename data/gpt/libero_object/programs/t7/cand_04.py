def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    breakfast = (
        "juice", "milk", "cereal", "oatmeal", "oats", "granola",
        "bread", "toast", "bagel", "croissant", "muffin",
        "pancake", "waffle", "egg", "eggs", "bacon", "sausage",
        "yogurt", "yoghurt", "butter", "jam", "honey", "syrup",
        "coffee", "tea", "apple", "banana", "orange", "berries"
    )
    for obj in objects:
        words = obj.description.lower().replace("-", " ").split()
        if obj.category != "basket" and any(w in words for w in breakfast):
            robot.grasp(obj)
            robot.place_on(basket)
