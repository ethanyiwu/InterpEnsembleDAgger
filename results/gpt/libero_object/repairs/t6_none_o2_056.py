def program(robot):
    breakfast = (
        "cereal", "milk", "orange juice", "apple juice", "coffee", "tea",
        "bread", "toast", "oatmeal", "oats", "pancake", "pancakes",
        "waffle", "waffles", "egg", "eggs", "bacon", "yogurt",
        "bagel", "bagels", "croissant", "butter", "jam", "marmalade",
        "breakfast", "granola", "cream cheese",
    )

    def is_breakfast(obj):
        description = " " + obj.description.lower().replace("-", " ") + " "
        return obj.category != "basket" and any(
            f" {food} " in description for food in breakfast
        )

    for attempt in range(4):
        objects = robot.objects()
        basket = next((obj for obj in objects if obj.category == "basket"), None)
        if basket is None:
            return

        def inside(obj):
            return all(
                abs(position - center) < size / 2
                for position, center, size in zip(obj.pos, basket.pos, basket.size)
            )

        remaining = [obj for obj in objects if is_breakfast(obj) and not inside(obj)]
        if not remaining:
            return

        remaining.sort(key=lambda obj: obj.size[2], reverse=(attempt % 2 == 0))
        for obj in remaining:
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            robot.place_on(basket)
