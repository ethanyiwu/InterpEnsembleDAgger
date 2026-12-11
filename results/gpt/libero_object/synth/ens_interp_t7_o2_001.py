def program(robot):
    objects = robot.objects()
    basket = next((obj for obj in objects if obj.category == "basket"), None)
    if basket is None:
        return

    breakfast = (
        "cereal", "milk", "orange juice", "apple juice", "coffee", "tea",
        "bread", "toast", "oatmeal", "oats", "pancake", "pancakes",
        "waffle", "waffles", "egg", "eggs", "bacon", "yogurt",
        "bagel", "bagels", "croissant", "butter", "jam", "marmalade",
        "breakfast", "granola", "cream cheese",
    )
    for obj in sorted(objects, key=lambda obj: (obj.description.lower(), obj.pos)):
        if obj.category == "basket":
            continue
        name = " " + obj.description.lower().replace("-", " ") + " "
        if obj.category == "cream_cheese" or any(f" {item} " in name for item in breakfast):
            robot.grasp(obj)
            robot.place_on(basket)
