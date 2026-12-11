def program(robot):
    objects = robot.objects()
    basket = next((obj for obj in objects if obj.category == "basket"), None)
    if basket is None:
        return

    breakfast = (
        "cereal", "milk", "orange juice", "apple juice", "coffee", "tea",
        "bread", "toast", "oatmeal", "oats", "pancake", "pancakes",
        "waffle", "waffles", "egg", "eggs", "bacon", "yogurt",
        "bagel", "bagels", "croissant", "croissants", "jam",
        "marmalade", "breakfast", "granola",
    )
    for obj in objects:
        description = " " + obj.description.lower().replace("-", " ") + " "
        if obj.category != "basket" and any(f" {item} " in description for item in breakfast):
            robot.grasp(obj)
            robot.place_on(basket)
