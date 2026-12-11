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
            f" {item} " in description for item in breakfast
        )

    def in_basket(obj, basket):
        x, y, z = obj.pos
        bx, by, bz = basket.pos
        width, depth, height = basket.size
        return (
            abs(x - bx) <= width / 2
            and abs(y - by) <= depth / 2
            and z >= bz - height / 2
            and z - obj.size[2] / 2 < bz + height / 2
        )

    for _ in range(3):
        objects = robot.objects()
        basket = next(obj for obj in objects if obj.category == "basket")
        remaining = [
            obj for obj in objects
            if is_breakfast(obj) and not in_basket(obj, basket)
        ]
        if not remaining:
            return

        for obj in sorted(remaining, key=lambda obj: obj.size[2], reverse=True):
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            robot.place_on(basket)
