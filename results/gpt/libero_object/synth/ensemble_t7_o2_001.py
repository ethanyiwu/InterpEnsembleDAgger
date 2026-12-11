def program(robot):
    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
    breakfast = (
        "cereal", "milk", "orange juice", "apple juice", "coffee", "tea",
        "bread", "toast", "oatmeal", "oats", "pancake", "pancakes",
        "waffle", "waffles", "egg", "eggs", "bacon", "yogurt",
        "bagel", "bagels", "croissant", "butter", "cream cheese",
        "jam", "marmalade", "breakfast", "granola",
    )

    for obj in objects:
        if obj.category == "basket":
            continue
        description = " " + obj.description.lower().replace("-", " ") + " "
        if obj.category == "cream_cheese" or any(
            " " + food + " " in description for food in breakfast
        ):
            robot.grasp(obj)
            robot.place_on(basket)
