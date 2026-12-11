def program(robot):
    objects = robot.objects()
    basket = next(obj for obj in objects if obj.category == "basket")
    breakfast = (
        "cereal", "milk", "orange juice", "apple juice", "coffee", "tea",
        "bread", "toast", "oatmeal", "oats", "pancake", "pancakes",
        "waffle", "waffles", "egg", "eggs", "bacon", "yogurt",
        "bagel", "bagels", "croissant", "butter", "jam", "marmalade",
        "breakfast", "granola", "cream cheese", "chocolate pudding box",
    )

    for obj in sorted(objects, key=lambda obj: obj.size[2], reverse=True):
        description = " " + obj.description.lower().replace("-", " ") + " "
        if obj is not basket and any(f" {item} " in description for item in breakfast):
            robot.grasp(obj)
            robot.place_on(basket)
