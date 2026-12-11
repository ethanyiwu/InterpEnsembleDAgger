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

        pending = []
        for obj in objects:
            if obj.category == "basket":
                continue
            description = " " + obj.description.lower().replace("-", " ") + " "
            if not any(f" {item} " in description for item in breakfast):
                continue
            if all(
                abs(center - target) < width / 2
                for center, target, width in zip(obj.pos, basket.pos, basket.size)
            ):
                continue
            pending.append(obj)

        if not pending:
            return

        for obj in sorted(pending, key=lambda obj: obj.size[2], reverse=attempt != 1):
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            robot.place_on(basket)
