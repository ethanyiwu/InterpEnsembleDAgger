def program(robot):
    objects = robot.objects()
    basket = next((obj for obj in objects if obj.category == "basket"), None)
    if basket is None:
        return

    breakfast = (
        "cereal", "oatmeal", "porridge", "granola", "muesli", "egg", "eggs",
        "bacon", "breakfast sausage", "bread", "toast", "bagel", "muffin",
        "croissant", "pancake", "waffle", "yogurt", "yoghurt", "milk",
        "cream cheese", "coffee", "tea", "juice", "banana", "berries",
        "strawberry", "blueberry", "grapefruit", "butter", "jam",
        "marmalade", "honey", "maple syrup",
    )

    for obj in objects:
        if obj.category == "basket":
            continue
        words = "".join(c if c.isalnum() else " " for c in obj.description.lower())
        description = " " + " ".join(words.split()) + " "
        if obj.category != "cream_cheese" and not any(
            f" {food} " in description for food in breakfast
        ):
            continue
        for _ in range(3):
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            robot.place_on(basket)
            break
