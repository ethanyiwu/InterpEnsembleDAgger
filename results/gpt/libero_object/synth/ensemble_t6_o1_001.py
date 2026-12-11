def program(robot):
    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
    breakfast = (
        "cereal", "milk", "orange juice", "apple juice", "coffee", "tea",
        "bread", "toast", "oatmeal", "oats", "pancake", "pancakes",
        "waffle", "waffles", "egg", "eggs", "bacon", "yogurt",
        "bagel", "bagels", "croissant", "butter", "cream cheese",
        "jam", "marmalade", "granola", "breakfast",
    )
    for obj in objects:
        description = " " + obj.description.lower().replace("-", " ") + " "
        if obj is not basket and (
            obj.category == "cream_cheese"
            or any(" " + item + " " in description for item in breakfast)
        ):
            robot.grasp(obj)
            robot.place_on(basket)
