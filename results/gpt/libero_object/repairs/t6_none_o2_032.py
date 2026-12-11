def program(robot):
    breakfast = (
        "cereal", "milk", "orange juice", "apple juice", "coffee", "tea",
        "bread", "toast", "oatmeal", "oats", "pancake", "pancakes",
        "waffle", "waffles", "egg", "eggs", "bacon", "yogurt",
        "bagel", "bagels", "croissant", "butter", "jam", "marmalade",
        "breakfast", "granola", "cream cheese",
    )

    for _ in range(4):
        objects = robot.objects()
        basket = next(obj for obj in objects if obj.category == "basket")
        pending = []
        for obj in objects:
            if obj.category == "basket":
                continue
            description = " " + obj.description.lower().replace("-", " ") + " "
            if any(f" {item} " in description for item in breakfast):
                if not all(
                    abs(p - center) <= size / 2
                    for p, center, size in zip(obj.pos, basket.pos, basket.size)
                ):
                    pending.append(obj)

        if not pending:
            return
        for obj in sorted(pending, key=lambda obj: obj.size[2], reverse=True):
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            robot.place_on(basket)
