def program(robot):
    objects = robot.objects()
    basket = next(o for o in objects if o.category == "basket")
    breakfast = (
        "cereal", "oatmeal", "porridge", "granola", "muesli",
        "egg", "eggs", "bacon", "breakfast sausage",
        "bread", "toast", "bagel", "muffin", "croissant",
        "pancake", "waffle", "yogurt", "yoghurt",
        "milk", "coffee", "tea", "juice", "banana",
        "berries", "strawberry", "blueberry", "grapefruit",
        "butter", "jam", "marmalade", "honey", "maple syrup"
    )
    for obj in objects:
        description = " " + "".join(
            c if c.isalnum() else " " for c in obj.description.lower()
        ) + " "
        if obj is basket or not any(
            " " + food + " " in description for food in breakfast
        ):
            continue
        for _ in range(3):
            try:
                robot.grasp(obj)
                break
            except PrimitiveError:
                pass
        else:
            continue
        robot.place_on(basket)
