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

    for _ in range(3):
        objects = robot.objects()
        basket = next(obj for obj in objects if obj.category == "basket")
        x, y, z = basket.pos
        dx, dy, dz = basket.size

        def in_basket(obj):
            ox, oy, oz = obj.pos
            return (
                abs(ox - x) < dx / 2
                and abs(oy - y) < dy / 2
                and oz - obj.size[2] / 2 < z + dz / 2
            )

        remaining = [obj for obj in objects if is_breakfast(obj) and not in_basket(obj)]
        if not remaining:
            return
        for obj in sorted(remaining, key=lambda obj: obj.size[2], reverse=True):
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            robot.place_on(basket)
