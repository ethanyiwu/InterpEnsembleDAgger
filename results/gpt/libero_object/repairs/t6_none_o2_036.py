def program(robot):
    breakfast = (
        "cereal", "milk", "orange juice", "apple juice", "coffee", "tea",
        "bread", "toast", "oatmeal", "oats", "pancake", "pancakes",
        "waffle", "waffles", "egg", "eggs", "bacon", "yogurt",
        "bagel", "bagels", "croissant", "butter", "jam", "marmalade",
        "breakfast", "granola", "cream cheese",
    )

    for attempt in range(4):
        objects = robot.objects()
        basket = next(obj for obj in objects if obj.category == "basket")
        bx, by, bz = basket.pos
        width, depth, height = basket.size

        def in_basket(obj):
            x, y, z = obj.pos
            return (
                abs(x - bx) < width / 2
                and abs(y - by) < depth / 2
                and bz - height / 2 <= z
                and z - obj.size[2] / 2 < bz + height / 2
            )

        pending = []
        for obj in objects:
            description = " " + obj.description.lower().replace("-", " ") + " "
            if obj is not basket and any(f" {item} " in description for item in breakfast):
                if attempt == 0 or not in_basket(obj):
                    pending.append(obj)

        if not pending:
            return

        for obj in sorted(pending, key=lambda obj: obj.size[2], reverse=True):
            try:
                robot.grasp(obj)
            except PrimitiveError:
                continue
            robot.place_on(basket)
