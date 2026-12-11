def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    breakfast = (
        "cereal", "milk", "juice", "coffee", "tea", "toast", "bread",
        "oatmeal", "porridge", "pancake", "waffle", "egg", "bacon",
        "sausage", "yogurt", "yoghurt", "bagel", "croissant", "granola",
        "jam", "butter", "honey", "syrup", "breakfast"
    )
    for obj in objects:
        if obj is not basket and any(
            word in obj.description.lower() for word in breakfast
        ):
            robot.grasp(obj)
            robot.place_on(basket)
