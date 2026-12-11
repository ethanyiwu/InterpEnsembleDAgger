def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    breakfast = (
        "breakfast", "cereal", "milk", "orange juice", "apple juice",
        "coffee", "tea", "bread", "toast", "bagel", "croissant",
        "oatmeal", "oats", "pancake", "pancakes", "waffle", "waffles",
        "egg", "eggs", "bacon", "sausage", "yogurt", "yoghurt",
        "butter", "jam", "marmalade", "maple syrup"
    )
    for obj in objects:
        description = " " + obj.description.lower().replace("-", " ") + " "
        if obj.category != "basket" and any(
            " " + name + " " in description for name in breakfast
        ):
            for _ in range(3):
                try:
                    robot.grasp(obj)
                    break
                except PrimitiveError:
                    pass
            else:
                continue
            robot.place_on(basket)
