def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    breakfast = (
        "cereal", "milk", "orange juice", "apple juice", "coffee", "tea",
        "bread", "toast", "oatmeal", "oats", "pancake", "pancakes",
        "waffle", "waffles", "egg", "eggs", "bacon", "yogurt",
        "bagel", "bagels", "croissant", "butter", "jam", "marmalade",
        "breakfast", "granola"
    )
    for obj in objects:
        description = " " + obj.description.lower().replace("-", " ") + " "
        if obj is not basket and any(" " + word + " " in description
                                     for word in breakfast):
            robot.grasp(obj)
            robot.place_on(basket)
