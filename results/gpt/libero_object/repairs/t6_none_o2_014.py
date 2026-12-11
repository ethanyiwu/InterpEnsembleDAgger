def program(robot):
    breakfast = (
        "cereal", "milk", "orange juice", "apple juice", "coffee", "tea",
        "bread", "toast", "oatmeal", "oats", "pancake", "pancakes",
        "waffle", "waffles", "egg", "eggs", "bacon", "yogurt",
        "bagel", "bagels", "croissant", "butter", "jam", "marmalade",
        "breakfast", "granola", "cream cheese",
    )

    def is_breakfast(obj):
        words = "".join(c if c.isalnum() else " " for c in obj.description.lower())
        description = " " + " ".join(words.split()) + " "
        return any(f" {item} " in description for item in breakfast)

    def in_basket(obj, basket):
        return all(
            abs(position - center) <= size / 2
            for position, center, size in zip(obj.pos, basket.pos, basket.size)
        )

    for _ in range(4):
        objects = robot.objects()
        basket = next(obj for obj in objects if obj.category == "basket")
        pending = [
            obj for obj in objects
            if obj is not basket and is_breakfast(obj) and not in_basket(obj, basket)
        ]
        if not pending:
            return

        for obj in sorted(pending, key=lambda obj: obj.size[2], reverse=True):
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            robot.place_on(basket)
