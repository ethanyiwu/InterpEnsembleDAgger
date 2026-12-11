def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    breakfast = (
        "orange juice", "milk", "cereal", "oatmeal", "granola",
        "bread", "toast", "bagel", "croissant", "muffin",
        "egg", "bacon", "pancake", "waffle", "yogurt",
        "coffee", "tea", "jam", "marmalade", "butter", "maple syrup"
    )
    for obj in objects:
        words = obj.description.lower().replace("-", " ").split()
        description = " " + " ".join(words) + " "
        if obj.category != "basket" and any(
            " " + name + " " in description for name in breakfast
        ):
            robot.grasp(obj)
            robot.place_on(basket)
