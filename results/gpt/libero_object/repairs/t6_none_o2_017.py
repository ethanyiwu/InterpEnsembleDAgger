def program(robot):
    breakfast = (
        "cereal", "milk", "orange juice", "apple juice", "coffee", "tea",
        "bread", "toast", "oatmeal", "oats", "pancake", "pancakes",
        "waffle", "waffles", "egg", "eggs", "bacon", "yogurt",
        "bagel", "bagels", "croissant", "butter", "jam", "marmalade",
        "breakfast", "granola", "cream cheese",
    )

    for attempt in range(3):
        objects = robot.objects()
        basket = next(obj for obj in objects if obj.category == "basket")
        for obj in sorted(objects, key=lambda obj: obj.size[2], reverse=True):
            description = " " + obj.description.lower().replace("-", " ") + " "
            if obj is basket or not any(f" {item} " in description for item in breakfast):
                continue
            if attempt and all(
                abs(obj.pos[i] - basket.pos[i]) <= basket.size[i] / 2
                for i in range(3)
            ):
                continue
            try:
                robot.grasp(obj)
            except PrimitiveError:
                if attempt == 2:
                    raise
                continue
            robot.place_on(basket)
