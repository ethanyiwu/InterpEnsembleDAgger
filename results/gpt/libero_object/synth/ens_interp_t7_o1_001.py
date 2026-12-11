def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    breakfast = (
        "cereal", "milk", "orange juice", "apple juice", "coffee", "tea",
        "bread", "toast", "oatmeal", "oats", "pancake", "pancakes",
        "waffle", "waffles", "egg", "eggs", "bacon", "yogurt",
        "bagel", "bagels", "croissant", "butter", "jam", "marmalade",
        "breakfast", "granola", "cream cheese",
    )
    for obj in sorted(objects, key=lambda o: o.pos, reverse=True):
        if obj.category == "basket":
            continue
        description = " " + obj.description.lower().replace("-", " ").replace("_", " ") + " "
        if obj.category == "cream_cheese" or any(
            f" {item} " in description for item in breakfast
        ):
            robot.grasp(obj)
            robot.place_on(basket)
