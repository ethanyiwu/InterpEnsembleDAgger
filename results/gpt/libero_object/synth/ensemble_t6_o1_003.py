def program(robot):
    objects = robot.objects()
    basket = next((obj for obj in objects if obj.category == "basket"), None)
    if basket is None:
        return

    breakfast = (
        "milk", "orange juice", "apple juice", "cereal", "oatmeal",
        "granola", "yogurt", "bagel", "bagels", "toast", "croissant",
        "croissants", "pancake", "pancakes", "waffle", "waffles",
        "egg", "eggs", "bacon",
    )
    for obj in objects:
        name = " " + obj.description.lower().replace("-", " ") + " "
        if obj.category != "basket" and any(f" {food} " in name for food in breakfast):
            robot.grasp(obj)
            robot.place_on(basket)
